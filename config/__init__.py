# Configuration package for NewWave
from .streaming_config import (
    STREAMING_SERVERS,
    USER_AGENT,
    API_HEADERS,
    FALLBACK_SERVICES,
    get_enabled_servers,
)

__all__ = [
    'STREAMING_SERVERS',
    'USER_AGENT',
    'API_HEADERS',
    'FALLBACK_SERVICES',
    'get_enabled_servers',
]
