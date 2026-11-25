# NewWave - Modern Movie & Streaming App

A modern, responsive movie and TV show streaming application built with Flask, TMDB API, and multiple streaming server integrations.

## Features

### 🎬 Core Features
- **Browse trending movies and TV shows** from TMDB
- **Search functionality** with filters (type, genre, year, rating)
- **Detailed media pages** with posters, ratings, overview, and metadata
- **Dark/Light theme** with persistence via localStorage

### 📺 Streaming Features
- **Multiple streaming servers** (VidSrc, 2Embed, FlixHQ, FMovies, etc.)
- **Embedded video players** for direct streaming
- **Automatic fallback** to alternative sources
- **Quick stream options** on details pages
- **Watch page** with all available streaming sources

### 🎨 UI/UX
- Modern, responsive design with Tailwind CSS
- Smooth animations and transitions
- Mobile-friendly layout
- Intuitive navigation
- Error handling with user-friendly messages

## Screenshots

![Homepage](https://via.placeholder.com/800x450?text=NewWave+Homepage)
![Details Page](https://via.placeholder.com/800x450?text=Movie+Details)
![Watch Page](https://via.placeholder.com/800x450?text=Streaming+Page)

## Installation

### Prerequisites
- Python 3.7+
- pip (Python package manager)
- Git (optional)

### Quick Start

1. **Clone the repository:**
   ```bash
   git clone https://github.com/YOUR_USERNAME/newwave.git
   cd newwave
   ```

2. **Create a virtual environment:**
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables:**
   ```bash
   cp .env.example .env
   # Edit .env and add your TMDB API key
   ```

5. **Run the application:**
   ```bash
   bash devserver.sh
   # Or: python3 main.py
   ```

6. **Open in browser:**
   ```
   http://localhost:8080
   ```

## Configuration

### Environment Variables

Create a `.env` file in the project root with the following variables:

```env
# TMDB API Configuration
TMDB_API_KEY=your_tmdb_api_key_here
PORT=8080

# Streaming Configuration
STREAMING_ENABLED=true
CONSUMET_API_URL=https://api.consumet.org

# Cache Configuration
STREAMING_CACHE_ENABLED=true
STREAMING_CACHE_TTL=3600
```

### Get TMDB API Key

1. Go to [TMDB API](https://www.themoviedb.org/settings/api)
2. Request an API key
3. Copy the v3 auth key
4. Add it to your `.env` file

## Project Structure

```
newwave/
├── main.py                  # Flask application entry point
├── devserver.sh             # Development server script
├── requirements.txt          # Python dependencies
├── .env                     # Environment variables
├── .gitignore               # Git ignore rules
├── README.md                # Project documentation
├── STREAMING_FEATURES.md    # Streaming features documentation
├── config/                  # Configuration files
│   ├── __init__.py
│   └── streaming_config.py  # Streaming server configurations
├── routes/                  # Route definitions
│   └── __init__.py
├── src/                     # Source code
│   └── blueprints/          # Flask blueprints
│       ├── __init__.py
│       ├── movies.py        # Movie/TV routes
│       └── streaming.py     # Streaming routes
└── templates/               # HTML templates
    ├── base.html            # Base template
    ├── index.html           # Home page
    ├── details.html         # Media details page
    └── watch.html           # Watch/streaming page
```

## Usage

### Browse Movies & TV Shows
1. Visit `http://localhost:8080`
2. Browse trending content on the homepage
3. Click on any card to view details

### Search
1. Use the search bar in the navigation
2. Apply filters (type, genre, year, rating)
3. View search results in a grid layout

### Watch Content
1. Click on a movie/TV show
2. Click "Watch Now" button
3. Select a streaming server
4. Enjoy the content!

### Available Streaming Servers
- VidSrc
- 2Embed
- SuperEmbed
- EmbedMe
- StreamTape
- FlixHQ
- FMovies
- VidCloud
- GogoAnime
- Zoro
- Crunchyroll

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | Home page with trending media |
| GET | `/search` | Search for movies/TV shows |
| GET | `/details/<media_type>/<tmdb_id>` | Get media details |
| GET | `/watch/<media_type>/<tmdb_id>` | Watch page with streaming options |
| GET | `/stream/<media_type>/<tmdb_id>` | Get streaming servers (JSON) |
| GET | `/stream/<media_type>/<tmdb_id>/<server>` | Get embed URL (JSON) |

## Technologies Used

- **Backend:** Flask (Python)
- **Frontend:** HTML5, CSS3, JavaScript
- **Styling:** Tailwind CSS
- **APIs:** TMDB, Consumet
- **Icons:** SVG inline
- **Fonts:** Inter (Google Fonts)

## Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/your-feature`)
3. Commit your changes (`git commit -m 'Add some feature'`)
4. Push to the branch (`git push origin feature/your-feature`)
5. Open a Pull Request

## License

This project is open source and available under the [MIT License](LICENSE).

## Acknowledgments

- [TMDB](https://www.themoviedb.org/) - Movie and TV show data
- [Consumet](https://api.consumet.org/) - Streaming API
- [Tailwind CSS](https://tailwindcss.com/) - CSS framework
- [Flask](https://flask.palletsprojects.com/) - Web framework

## Support

For issues, questions, or suggestions:
- Open an issue on GitHub
- Contact the maintainer

---

**Made with ❤️ for movie lovers everywhere**

*NewWave - Your modern streaming companion*
