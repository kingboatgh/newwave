"""
Streaming Configuration for NewWave
This file contains configuration for various streaming servers and APIs
"""

# Primary streaming APIs
STREAMING_APIS = {
    'consumet': {
        'base_url': 'https://api.consumet.org',
        'endpoints': {
            'flixhq': '/movies/flixhq',
            'fmovies': '/movies/fmovies',
            'vidcloud': '/movies/vidcloud',
            'gogoanime': '/anime/gogoanime',
            'zoro': '/anime/zoro',
            'crunchyroll': '/anime/crunchyroll',
        },
        'enabled': True,
        'rate_limit': 100,  # requests per hour
        'timeout': 10,  # seconds
    },
    'vidsrc': {
        'base_url': 'https://vidsrc.xyz',
        'embed_pattern': '/embed/movie/{tmdb_id}',
        'enabled': True,
    },
    '2embed': {
        'base_url': 'https://www.2embed.to',
        'embed_pattern': '/embed/{tmdb_id}?z={imdb_id}',
        'enabled': True,
    },
    'superembed': {
        'base_url': 'https://multiembed.mov',
        'embed_pattern': '/direct.php?video_id={imdb_id}&tmdb={tmdb_id}',
        'enabled': True,
    },
    'embedme': {
        'base_url': 'https://embedme.to',
        'embed_pattern': '/movie/{tmdb_id}',
        'enabled': True,
    },
    'streamtape': {
        'base_url': 'https://streamtape.com',
        'embed_pattern': '/e/{imdb_id}',
        'enabled': True,
    },
    'flixhq': {
        'base_url': 'https://flixhq.to',
        'watch_pattern': '/movie/watch-{tmdb_id}',
        'enabled': True,
    },
    'fmovies': {
        'base_url': 'https://fmovies.to',
        'watch_pattern': '/movie/{imdb_id}',
        'enabled': True,
    },
    'gogoanime': {
        'base_url': 'https://gogoanime.to',
        'watch_pattern': '/watch/{tmdb_id}',
        'enabled': True,
    },
}

# Streaming server priorities (higher = tried first)
STREAMING_PRIORITIES = [
    'flixhq',
    'fmovies',
    'vidcloud',
    'vidsrc',
    '2embed',
    'superembed',
    'gogoanime',
    'zoro',
    'crunchyroll',
]

# Quality preferences
QUALITY_PREFERENCES = ['4K', '1080p', '720p', '480p', '360p']

# Supported media types
SUPPORTED_MEDIA_TYPES = ['movie', 'tv', 'anime']

# User agent for requests
USER_AGENT = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'

# Headers for API requests
API_HEADERS = {
    'User-Agent': USER_AGENT,
    'Accept': 'application/json',
    'Accept-Language': 'en-US,en;q=0.9',
    'Referer': 'https://newwave-streaming.app',
}

# Proxy configuration (optional)
PROXY_CONFIG = {
    'enabled': False,
    'http': None,
    'https': None,
}

# Cache configuration
CACHE_CONFIG = {
    'enabled': True,
    'ttl': 3600,  # 1 hour in seconds
    'max_size': 100,  # max cached items
}

# Fallback streaming services
FALLBACK_SERVICES = [
    {
        'name': 'Google Search',
        'url': 'https://www.google.com/search?q={title}+watch+online+free',
        'type': 'search',
    },
    {
        'name': 'JustWatch',
        'url': 'https://www.justwatch.com/us/search?q={title}',
        'type': 'search',
    },
    {
        'name': 'Where to Watch',
        'url': 'https://www.wheretowatch.com/search?q={title}',
        'type': 'search',
    },
]

def get_streaming_server(server_name):
    """Get configuration for a specific streaming server."""
    for api_name, config in STREAMING_APIS.items():
        if api_name == server_name:
            return config
        if 'endpoints' in config and server_name in config['endpoints']:
            return {
                **config,
                'endpoint': config['endpoints'][server_name],
            }
    return None

def get_enabled_servers():
    """Get list of all enabled streaming servers."""
    enabled = []
    for api_name, config in STREAMING_APIS.items():
        if config.get('enabled', False):
            if 'endpoints' in config:
                for endpoint_name in config['endpoints']:
                    enabled.append({
                        'name': endpoint_name,
                        'api': api_name,
                        'base_url': config['base_url'],
                        'endpoint': config['endpoints'][endpoint_name],
                    })
            else:
                enabled.append({
                    'name': api_name,
                    'api': api_name,
                    'base_url': config['base_url'],
                    'embed_pattern': config.get('embed_pattern'),
                    'watch_pattern': config.get('watch_pattern'),
                })
    return enabled
