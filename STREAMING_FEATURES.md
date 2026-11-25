# NewWave Streaming Features

## Overview
This document describes the streaming server integration added to the NewWave movie/streaming app.

## New Features Added

### 1. Streaming Server Integration
- **New Blueprint**: `src/blueprints/streaming.py` - Handles all streaming-related routes
- **Multiple Streaming Sources**: Integration with popular streaming APIs and embed services
- **Watch Page**: Dedicated page for streaming media with embedded players

### 2. Available Streaming Servers

#### API-Based Servers (via Consumet)
- **FlixHQ** - Movies and TV shows
- **FMovies** - Movies and TV shows  
- **VidCloud** - Movies and TV shows
- **GogoAnime** - Anime
- **Zoro** - Anime
- **Crunchyroll** - Anime

#### Direct Embed Servers
- **VidSrc** - High-quality movie streaming
- **2Embed** - Multi-source streaming
- **SuperEmbed** - Multi-embed service
- **EmbedMe** - Movie streaming
- **StreamTape** - Video hosting

### 3. New Routes

| Route | Description |
|-------|-------------|
| `/stream/<media_type>/<tmdb_id>` | Get available streaming servers (JSON API) |
| `/stream/<media_type>/<tmdb_id>/<server>` | Get embed URL for specific server (JSON API) |
| `/watch/<media_type>/<tmdb_id>` | Render watch page with streaming options |

### 4. New Templates

#### `templates/watch.html`
- Displays media information with poster and details
- Shows available streaming servers with embedded players
- Includes fallback options if no streams are found
- Responsive design with iframe support

### 5. Configuration

#### `config/streaming_config.py`
- Streaming API configurations
- Server priorities and preferences
- Quality preferences (4K, 1080p, 720p, etc.)
- Cache and proxy configurations
- Fallback streaming services

#### `.env` Updates
```env
STREAMING_ENABLED=true
STREAMING_API_KEY=
CONSUMET_API_URL=https://api.consumet.org
STREAMING_CACHE_ENABLED=true
STREAMING_CACHE_TTL=3600
```

### 6. UI Enhancements

#### Details Page (`templates/details.html`)
- Added "Watch Now" button linking to watch page
- Added quick stream options (VidSrc, 2Embed, FlixHQ)
- Improved layout and spacing

#### Base Template (`templates/base.html`)
- Added iframe styles for streaming
- Added loading spinner animation
- Improved responsive design

## How It Works

### Streaming Flow
1. User clicks "Watch Now" on a movie/TV show details page
2. App redirects to `/watch/<media_type>/<tmdb_id>`
3. Watch page:
   - Fetches media details from TMDB
   - Attempts to fetch streaming sources from Consumet API
   - Falls back to direct embed links if API fails
   - Renders embedded players for each available stream
4. User can select any working stream to watch

### Server Priority
The app tries servers in this order:
1. FlixHQ (via Consumet API)
2. FMovies (via Consumet API)
3. VidCloud (via Consumet API)
4. VidSrc (direct embed)
5. 2Embed (direct embed)
6. SuperEmbed (direct embed)

### Fallback Options
If no streams are found automatically, the watch page provides:
- Direct links to popular streaming services
- Google Search for the movie title
- JustWatch integration for legal streaming options

## Usage Examples

### Watch a Movie
```
1. Go to http://localhost:8080
2. Click on any movie/TV show
3. Click "Watch Now" button
4. Select a streaming server
5. Enjoy the content!
```

### API Usage
```bash
# Get available streams for a movie
curl http://localhost:8080/stream/movie/12345

# Get embed URL for specific server
curl http://localhost:8080/stream/movie/12345/vidsrc
```

## Technical Details

### Dependencies
- Flask (already installed)
- requests (already installed)
- python-dotenv (already installed)

### Error Handling
- Graceful fallbacks if Consumet API is unavailable
- Multiple streaming sources for redundancy
- User-friendly error messages
- Iframe error handling with fallback displays

### Performance
- Caching enabled (configurable via .env)
- Timeout handling for API requests
- Lazy loading of streaming sources

## Customization

### Add New Streaming Server
Edit `config/streaming_config.py`:
```python
STREAMING_APIS['new_server'] = {
    'base_url': 'https://api.newserver.com',
    'embed_pattern': '/embed/{tmdb_id}',
    'enabled': True,
}
```

### Change Server Priority
Edit `STREAMING_PRIORITIES` in `config/streaming_config.py`:
```python
STREAMING_PRIORITIES = [
    'my_favorite_server',
    'flixhq',
    'fmovies',
    # ...
]
```

### Disable Caching
Edit `.env`:
```env
STREAMING_CACHE_ENABLED=false
```

## Troubleshooting

### No Streams Found
1. Check if STREAMING_ENABLED=true in .env
2. Verify internet connection
3. Try refreshing the page
4. Check if the media has a valid TMDB ID

### Embed Not Working
1. Some servers may be blocked in your region
2. Try a different server from the list
3. Check browser console for errors
4. Disable ad-blockers that might block iframes

### API Errors
1. Verify Consumet API is accessible
2. Check rate limits (100 requests/hour default)
3. Try again later if rate limited

## Legal Notice
This app provides links to third-party streaming services. The availability and legality of content on these services may vary by region. Users are responsible for ensuring they comply with local laws and regulations regarding streaming content.

## Future Enhancements
- [ ] User authentication and watch history
- [ ] Bookmark favorite movies/shows
- [ ] Subtitle support
- [ ] Quality selection
- [ ] Download options
- [ ] Chromecast support
- [ ] Mobile app integration
