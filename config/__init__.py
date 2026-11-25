# Configuration package for NewWave
from .streaming_config import (
    STREAMING_APIS,
    STREAMING_PRIORITIES,
    QUALITY_PREFERENCES,
    SUPPORTED_MEDIA_TYPES,
    USER_AGENT,
    API_HEADERS,
    PROXY_CONFIG,
    CACHE_CONFIG,
    FALLBACK_SERVICES,
    get_streaming_server,
    get_enabled_servers,
)

__all__ = [
    'STREAMING_APIS',
    'STREAMING_PRIORITIES',
    'QUALITY_PREFERENCES',
    'SUPPORTED_MEDIA_TYPES',
    'USER_AGENT',
    'API_HEADERS',
    'PROXY_CONFIG',
    'CACHE_CONFIG',
    'FALLBACK_SERVICES',
    'get_streaming_server',
    'get_enabled_servers',
]
