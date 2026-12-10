"""
Streaming configuration for NewWave.

This module keeps a small, explicit list of third-party embed providers.
Providers change frequently; keep this list curated and easy to update.
"""

# Embed providers used by the app (kept in sync with src/blueprints/streaming.py).
STREAMING_SERVERS = [
    {
        'id': 'vidsrc_to',
        'name': 'VidSrc.to',
        'type': 'embed',
        'movie': 'https://vidsrc.to/embed/movie/{tmdb_id}',
        'tv': 'https://vidsrc.to/embed/tv/{tmdb_id}/{season}/{episode}',
    },
    {
        'id': 'vidsrc_embed_ru',
        'name': 'VidSrc Embed (RU)',
        'type': 'embed',
        'movie': 'https://vidsrc-embed.ru/embed/movie/{tmdb_id}',
        'tv': 'https://vidsrc-embed.ru/embed/tv/{tmdb_id}-{season}-{episode}',
    },
    {
        'id': 'vidsrc_me',
        'name': 'VidSrc.me',
        'type': 'embed',
        'movie': 'https://vidsrc.net/embed/movie?tmdb={tmdb_id}',
        'tv': 'https://vidsrc.net/embed/tv?tmdb={tmdb_id}&season={season}&episode={episode}',
    },
    {
        'id': 'videasy',
        'name': 'Videasy',
        'type': 'embed',
        'movie': 'https://player.videasy.net/movie/{tmdb_id}',
        'tv': 'https://player.videasy.net/tv/{tmdb_id}/{season}/{episode}',
    },
    {
        'id': '2embed_cc',
        'name': '2Embed',
        'type': 'embed',
        'movie': 'https://www.2embed.cc/embed/{tmdb_id}',
        'tv': 'https://www.2embed.cc/embedtv/{tmdb_id}&s={season}&e={episode}',
    },
    {
        'id': 'multiembed',
        'name': 'MultiEmbed',
        'type': 'embed',
        'movie': 'https://multiembed.mov/?video_id={tmdb_id}&tmdb=1',
        'tv': 'https://multiembed.mov/?video_id={tmdb_id}&tmdb=1&s={season}&e={episode}',
    },
    {
        'id': 'autoembed',
        'name': 'AutoEmbed',
        'type': 'embed',
        'movie': 'https://player.autoembed.cc/embed/movie/{tmdb_id}',
        'tv': 'https://player.autoembed.cc/embed/tv/{tmdb_id}/{season}/{episode}',
    },
]

USER_AGENT = (
    'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) '
    'AppleWebKit/537.36 (KHTML, like Gecko) '
    'Chrome/124.0.0.0 Safari/537.36'
)

API_HEADERS = {
    'User-Agent': USER_AGENT,
    'Accept': 'application/json,text/plain,*/*',
    'Accept-Language': 'en-US,en;q=0.9',
}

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
]


def get_enabled_servers():
    """Return the configured embed servers (all enabled by default)."""
    return list(STREAMING_SERVERS)
