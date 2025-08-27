# YouTube Video Downloader

A simple Streamlit application for downloading YouTube videos in the lowest quality and maintaining organized file mappings.

## Features

- 🔗 **YouTube URL Input**: Easy-to-use interface for pasting YouTube video URLs
- ⬇️ **Low Quality Download**: Downloads videos in the lowest available quality to save storage space
- 💾 **MP4 Format**: Saves all videos in MP4 format for universal compatibility
- 📄 **URL Mapping Files**: Creates individual `.txt` files containing the original YouTube URL for each downloaded video
- 📋 **Collective Mapping**: Maintains a master `movies_mapping.txt` file with all video mappings
- 🧹 **Clean Filenames**: Automatically sanitizes video titles to create valid filenames
- 📊 **Video Information**: Displays video metadata before download (title, duration, views)

## Installation

1. Clone or download this repository
2. Install the required dependencies:

```bash
pip install streamlit yt-dlp
```

## Usage

1. Run the Streamlit application:

```bash
streamlit run app.py
```

2. Open your web browser and navigate to the provided local URL (usually `http://localhost:8501`)

3. Paste a YouTube video URL into the input field

4. Click "📥 Pobierz film" (Download Video) to start the download process

## File Structure

After downloading videos, the following file structure will be created:

```
project_directory/
├── app.py
├── README.md
├── downloads/
│   ├── video_title_1.mp4
│   ├── video_title_1.txt
│   ├── video_title_2.mp4
│   ├── video_title_2.txt
│   └── ...
└── movies_mapping.txt
```

### File Descriptions

- **`downloads/video_title.mp4`**: The downloaded video file in MP4 format
- **`downloads/video_title.txt`**: Contains the original YouTube URL for the corresponding video
- **`movies_mapping.txt`**: Master file containing all video mappings in the format: `video_title: youtube_url`

## Technical Details

- **Video Quality**: Downloads in the worst available quality to minimize file size
- **Format Priority**: Prefers MP4 format, falls back to other formats if necessary
- **Filename Sanitization**: Removes invalid characters and limits filename length
- **Error Handling**: Comprehensive error handling with user-friendly messages

## Dependencies

- **streamlit**: Web application framework
- **yt-dlp**: YouTube video downloader (successor to youtube-dl)
- **pathlib**: File path handling
- **re**: Regular expressions for filename cleaning
- **os**: Operating system interface

## Future Enhancements

- 🤖 **OpenAI Integration**: Planned feature for intelligent filename generation using OpenAI API (currently commented out)
- 📱 **Mobile Optimization**: Enhanced mobile interface
- 🎵 **Audio-only Downloads**: Option to download audio tracks only
- 📊 **Download History**: Enhanced tracking and management of downloaded content
- 🔄 **Batch Downloads**: Support for downloading multiple videos at once

## Limitations

- Requires active internet connection
- Download speed depends on video size and internet connection
- Some videos may not be available due to regional restrictions or privacy settings
- Large videos may take considerable time to download

## License

This project is provided as-is for educational and personal use. Please respect YouTube's Terms of Service and copyright laws when downloading content.

## Contributing

Feel free to submit issues, feature requests, or pull requests to improve this application.

## Disclaimer

This tool is for personal use only. Users are responsible for complying with YouTube's Terms of Service and applicable copyright laws. The developers are not responsible for any misuse of this application.

