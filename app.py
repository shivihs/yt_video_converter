import streamlit as st
import yt_dlp
import os
import re
from pathlib import Path
import openai
from datetime import datetime

# Konfiguracja strony
st.set_page_config(
    page_title="YouTube Video Downloader",
    page_icon="🎥",
    layout="wide"
)

st.title("🎥 YouTube Video Downloader")
st.markdown("Aplikacja do pobierania filmów z YouTube w najniższej jakości")

# Funkcja do czyszczenia nazwy pliku
def clean_filename(filename):
    """Czyści nazwę pliku z niedozwolonych znaków"""
    # Usuwa niedozwolone znaki i zastępuje je podkreślnikami
    cleaned = re.sub(r'[<>:"/\\|?*]', '_', filename)
    # Usuwa wielokrotne podkreślniki
    cleaned = re.sub(r'_+', '_', cleaned)
    # Usuwa podkreślniki z początku i końca
    cleaned = cleaned.strip('_')
    # Ogranicza długość nazwy
    if len(cleaned) > 100:
        cleaned = cleaned[:100]
    return cleaned

# Funkcja do pobierania informacji o filmie
def get_video_info(url):
    """Pobiera informacje o filmie z YouTube"""
    try:
        ydl_opts = {
            'quiet': True,
            'no_warnings': True,
        }
        
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=False)
            return {
                'title': info.get('title', 'Unknown'),
                'duration': info.get('duration', 0),
                'uploader': info.get('uploader', 'Unknown'),
                'view_count': info.get('view_count', 0)
            }
    except Exception as e:
        st.error(f"Błąd podczas pobierania informacji o filmie: {str(e)}")
        return None

# Funkcja do pobierania filmu
def download_video(url, output_path="downloads"):
    """Pobiera film z YouTube w najniższej jakości"""
    try:
        # Tworzy folder downloads jeśli nie istnieje
        Path(output_path).mkdir(exist_ok=True)
        
        # Konfiguracja yt-dlp dla najniższej jakości
        ydl_opts = {
            'format': 'worst[ext=mp4]/worst',  # Najniższa jakość w mp4
            'outtmpl': f'{output_path}/%(title)s.%(ext)s',
            'quiet': True,
            'no_warnings': True,
        }
        
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            # Pobiera informacje o filmie
            info = ydl.extract_info(url, download=False)
            title = info.get('title', 'Unknown')
            clean_title = clean_filename(title)
            
            # Aktualizuje ścieżkę wyjściową z czystą nazwą
            ydl_opts['outtmpl'] = f'{output_path}/{clean_title}.%(ext)s'
            
            # Pobiera film
            with yt_dlp.YoutubeDL(ydl_opts) as ydl_download:
                ydl_download.download([url])
            
            # Zwraca ścieżkę do pobranego pliku
            video_path = f'{output_path}/{clean_title}.mp4'
            return video_path, clean_title, title
            
    except Exception as e:
        st.error(f"Błąd podczas pobierania filmu: {str(e)}")
        return None, None, None

# Funkcja do zapisywania pliku txt z URL
def save_url_file(video_path, url):
    """Zapisuje plik txt z URL filmu"""
    try:
        txt_path = video_path.replace('.mp4', '.txt')
        with open(txt_path, 'w', encoding='utf-8') as f:
            f.write(url)
        return txt_path
    except Exception as e:
        st.error(f"Błąd podczas zapisywania pliku URL: {str(e)}")
        return None

# Funkcja do aktualizacji pliku zbiorczego
def update_movies_mapping(clean_title, url, mapping_file="movies_mapping.txt"):
    """Aktualizuje plik zbiorczy z mapowaniem filmów"""
    try:
        with open(mapping_file, 'a', encoding='utf-8') as f:
            f.write(f"{clean_title}: {url}\n")
        return True
    except Exception as e:
        st.error(f"Błąd podczas aktualizacji pliku mapowania: {str(e)}")
        return False

# Funkcja wykorzystująca OpenAI (opcjonalna)
def enhance_title_with_openai(title):
    """Opcjonalnie ulepsza tytuł filmu używając OpenAI"""
    try:
        if st.session_state.get('use_openai', False):
            client = openai.OpenAI()
            
            response = client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "Jesteś asystentem, który pomaga w tworzeniu czytelnych nazw plików. Przekształć podany tytuł filmu YouTube na krótką, czytelną nazwę pliku (maksymalnie 50 znaków, bez znaków specjalnych)."},
                    {"role": "user", "content": f"Tytuł filmu: {title}"}
                ],
                max_tokens=100,
                temperature=0.3
            )
            
            enhanced_title = response.choices[0].message.content.strip()
            return clean_filename(enhanced_title)
        else:
            return clean_filename(title)
    except Exception as e:
        st.warning(f"Błąd OpenAI, używam standardowego czyszczenia: {str(e)}")
        return clean_filename(title)

# Interface użytkownika
st.markdown("---")


# Input dla URL YouTube
youtube_url = st.text_input(
    "🔗 Wklej URL filmu z YouTube:",
    placeholder="https://www.youtube.com/watch?v=...",
    help="Wklej pełny link do filmu z YouTube"
)


# # Opcje konfiguracji
# col1, col2 = st.columns([2, 1])

# with col1:
#     # Input dla URL YouTube
#     youtube_url = st.text_input(
#         "🔗 Wklej URL filmu z YouTube:",
#         placeholder="https://www.youtube.com/watch?v=...",
#         help="Wklej pełny link do filmu z YouTube"
#     )

# with col2:
#     # Opcja użycia OpenAI
#     use_openai = st.checkbox(
#         "🤖 Użyj OpenAI do nazw plików",
#         help="Wykorzystaj OpenAI do generowania lepszych nazw plików"
#     )
#     st.session_state['use_openai'] = use_openai

# Przycisk pobierania
if st.button("📥 Pobierz film", type="primary", use_container_width=True):
    if youtube_url:
        # Sprawdza czy URL jest prawidłowy
        if 'youtube.com' in youtube_url or 'youtu.be' in youtube_url:
            
            with st.spinner("Pobieranie informacji o filmie..."):
                video_info = get_video_info(youtube_url)
            
            if video_info:
                # Wyświetla informacje o filmie
                st.success("✅ Znaleziono film!")
                
                col1, col2, col3 = st.columns(3)
                with col1:
                    st.metric("Tytuł", video_info['title'][:30] + "..." if len(video_info['title']) > 30 else video_info['title'])
                with col2:
                    st.metric("Czas trwania", f"{video_info['duration']//60}:{video_info['duration']%60:02d}")
                with col3:
                    st.metric("Wyświetlenia", f"{video_info['view_count']:,}" if video_info['view_count'] else "N/A")
                
                # Pobiera film
                with st.spinner("Pobieranie filmu w najniższej jakości..."):
                    video_path, clean_title, original_title = download_video(youtube_url)
                
                if video_path and clean_title:
                    # # Opcjonalnie używa OpenAI do ulepszenia nazwy
                    # if use_openai:
                    #     with st.spinner("Ulepszanie nazwy pliku z OpenAI..."):
                    #         enhanced_title = enhance_title_with_openai(original_title)
                    #         if enhanced_title != clean_title:
                    #             # Zmienia nazwę pliku
                    #             old_path = video_path
                    #             new_path = video_path.replace(clean_title, enhanced_title)
                    #             try:
                    #                 os.rename(old_path, new_path)
                    #                 video_path = new_path
                    #                 clean_title = enhanced_title
                    #             except:
                    #                 st.warning("Nie udało się zmienić nazwy pliku, używam oryginalnej")
                    
                    # Zapisuje plik txt z URL
                    txt_path = save_url_file(video_path, youtube_url)
                    
                    # Aktualizuje plik zbiorczy
                    mapping_updated = update_movies_mapping(clean_title, youtube_url)
                    
                    # Wyświetla wyniki
                    st.success("🎉 Film został pomyślnie pobrany!")
                    
                    col1, col2 = st.columns(2)
                    with col1:
                        st.info(f"📁 **Plik wideo:** `{video_path}`")
                        if txt_path:
                            st.info(f"📄 **Plik URL:** `{txt_path}`")
                    
                    with col2:
                        if mapping_updated:
                            st.info("📋 **Plik zbiorczy:** `movies_mapping.txt` zaktualizowany")
                        
                        # Informacje o pliku
                        if os.path.exists(video_path):
                            file_size = os.path.getsize(video_path) / (1024 * 1024)  # MB
                            st.metric("Rozmiar pliku", f"{file_size:.1f} MB")
                
        else:
            st.error("❌ Podaj prawidłowy URL YouTube!")
    else:
        st.warning("⚠️ Wklej URL filmu z YouTube")

# Sekcja z informacjami
st.markdown("---")
st.markdown("### 📋 Informacje o aplikacji")

col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    **Funkcjonalności:**
    - ⬇️ Pobieranie filmów w najniższej jakości
    - 💾 Zapis w formacie MP4
    - 📄 Tworzenie plików txt z URL
    - 📋 Zbiorczy plik mapowania
    """)
#    - 🤖 Opcjonalne ulepszanie nazw z OpenAI

with col2:
    st.markdown("""
    **Pliki wyjściowe:**
    - `nazwa_filmu.mp4` - pobrany film
    - `nazwa_filmu.txt` - URL filmu
    - `movies_mapping.txt` - zbiorczy plik mapowania
    """)

# Wyświetlanie zawartości pliku zbiorczego
if os.path.exists("movies_mapping.txt"):
    st.markdown("---")
    st.markdown("### 📋 Historia pobranych filmów")
    
    with open("movies_mapping.txt", "r", encoding="utf-8") as f:
        content = f.read()
    
    if content.strip():
        st.text_area("movies_mapping.txt", content, height=200)
    else:
        st.info("Plik mapowania jest pusty")

# Footer
st.markdown("---")
st.markdown(
    "<div style='text-align: center; color: gray;'>"
    "🎥 YouTube Video Downloader | Streamlit App"
    "</div>", 
    unsafe_allow_html=True
)
