import os
from flask import Blueprint, render_template, request, jsonify
import requests

from src.blueprints.movies import TMDB_API_URL, TMDB_IMAGE_BASE_URL

streaming_blueprint = Blueprint('streaming', __name__)

# Curated embed providers (tested/known patterns). These are third-party embeds.
# Movie patterns use {tmdb_id} and/or {imdb_id}. TV patterns also use {season}/{episode}.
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


def _get_tmdb_api_key():
    return os.environ.get('TMDB_API_KEY')


def _fetch_tmdb_media(media_type, tmdb_id):
    """Fetch basic TMDB details + external ids. Returns (media_info, error)."""
    api_key = _get_tmdb_api_key()
    if not api_key:
        return None, "TMDB_API_KEY is not configured. Add it to your .env file."

    if media_type not in ('movie', 'tv'):
        return None, "Unsupported media type."

    try:
        params = {'api_key': api_key, 'language': 'en-US'}
        details_url = f"{TMDB_API_URL}/{media_type}/{tmdb_id}"
        resp = requests.get(details_url, params=params, timeout=10)
        if resp.status_code != 200:
            return None, "Media not found."

        data = resp.json()
        media_info = {
            'tmdb_id': tmdb_id,
            'media_type': media_type,
            'title': data.get('title') if media_type == 'movie' else data.get('name'),
            'poster_path': data.get('poster_path'),
            'backdrop_path': data.get('backdrop_path'),
            'overview': data.get('overview'),
            'release_date': data.get('release_date') if media_type == 'movie' else data.get('first_air_date'),
            'vote_average': data.get('vote_average'),
            'imdb_id': None,
            'seasons': [],
        }

        # External IDs (IMDb)
        ext_url = f"{TMDB_API_URL}/{media_type}/{tmdb_id}/external_ids"
        ext_resp = requests.get(ext_url, params={'api_key': api_key}, timeout=10)
        if ext_resp.status_code == 200:
            media_info['imdb_id'] = ext_resp.json().get('imdb_id')

        # TV seasons (filter specials/empty)
        if media_type == 'tv':
            seasons = data.get('seasons', []) or []
            media_info['seasons'] = [
                s for s in seasons
                if s.get('season_number', 0) > 0 and s.get('episode_count', 0) > 0
            ]
        return media_info, None
    except requests.RequestException as e:
        return None, f"Could not reach TMDB: {e}"


def _build_streams(media_info, season=1, episode=1):
    """Build embed stream list for the given media."""
    streams = []
    imdb_id = (media_info.get('imdb_id') or '').replace('tt', '')
    ctx = {
        'tmdb_id': media_info['tmdb_id'],
        'imdb_id': imdb_id,
        'season': season,
        'episode': episode,
    }
    for server in STREAMING_SERVERS:
        pattern = server.get(media_info['media_type'])
        if not pattern:
            continue
        url = pattern.format(**ctx)
        streams.append({
            'server': server['id'],
            'name': server['name'],
            'url': url,
            'quality': 'HD',
            'type': 'embed',
        })
    return streams


def _parse_int(value, default, min_value=1, max_value=10000):
    try:
        num = int(value)
    except (TypeError, ValueError):
        return default
    return max(min_value, min(max_value, num))


@streaming_blueprint.route('/stream/<media_type>/<int:tmdb_id>')
def get_streaming_servers(media_type, tmdb_id):
    """Return available streaming embed URLs for a movie or TV show (JSON)."""
    season = _parse_int(request.args.get('season', 1), 1)
    episode = _parse_int(request.args.get('episode', 1), 1)

    media_info, error = _fetch_tmdb_media(media_type, tmdb_id)
    if error:
        status = 400 if "not configured" in error.lower() or "unsupported" in error.lower() else 404
        return jsonify({'success': False, 'error': error}), status

    streams = _build_streams(media_info, season=season, episode=episode)
    return jsonify({
        'success': True,
        'streams': streams,
        'media_type': media_type,
        'tmdb_id': tmdb_id,
        'season': season if media_type == 'tv' else None,
        'episode': episode if media_type == 'tv' else None,
    })


@streaming_blueprint.route('/stream/<media_type>/<int:tmdb_id>/<server>')
def get_stream_embed(media_type, tmdb_id, server):
    """Return a single server embed URL (JSON)."""
    season = _parse_int(request.args.get('season', 1), 1)
    episode = _parse_int(request.args.get('episode', 1), 1)

    media_info, error = _fetch_tmdb_media(media_type, tmdb_id)
    if error:
        status = 400 if "not configured" in error.lower() or "unsupported" in error.lower() else 404
        return jsonify({'success': False, 'error': error}), status

    server_cfg = next((s for s in STREAMING_SERVERS if s['id'] == server), None)
    if not server_cfg:
        return jsonify({'success': False, 'error': 'Server not available'}), 404

    pattern = server_cfg.get(media_type)
    if not pattern:
        return jsonify({'success': False, 'error': 'Server does not support this media type'}), 400

    imdb_id = (media_info.get('imdb_id') or '').replace('tt', '')
    url = pattern.format(tmdb_id=tmdb_id, imdb_id=imdb_id, season=season, episode=episode)
    return jsonify({
        'success': True,
        'embed_url': url,
        'server': server_cfg['name'],
        'quality': 'HD',
    })


@streaming_blueprint.route('/watch/<media_type>/<int:tmdb_id>')
def watch_page(media_type, tmdb_id):
    """Render the watch page with streaming options."""
    season = _parse_int(request.args.get('season', 1), 1)
    episode = _parse_int(request.args.get('episode', 1), 1)

    media_info, error = _fetch_tmdb_media(media_type, tmdb_id)
    if error:
        return render_template('watch.html', error=error, media=None, streams=[],
                               tmdb_image_base_url=TMDB_IMAGE_BASE_URL,
                               streaming_servers=STREAMING_SERVERS,
                               selected_season=season, selected_episode=episode)

    # Clamp season/episode for TV
    if media_type == 'tv' and media_info.get('seasons'):
        season_numbers = [s.get('season_number', 1) for s in media_info['seasons']]
        if season not in season_numbers:
            season = season_numbers[0]
        selected = next((s for s in media_info['seasons'] if s.get('season_number') == season), None)
        max_ep = (selected or {}).get('episode_count', 1) or 1
        episode = _parse_int(episode, 1, min_value=1, max_value=max_ep)

    streams = _build_streams(media_info, season=season, episode=episode)
    return render_template(
        'watch.html',
        media=media_info,
        streams=streams,
        tmdb_image_base_url=TMDB_IMAGE_BASE_URL,
        streaming_servers=STREAMING_SERVERS,
        selected_season=season,
        selected_episode=episode,
    )
