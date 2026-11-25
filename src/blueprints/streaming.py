import os
from flask import Blueprint, render_template, request, jsonify, redirect, url_for
import requests

streaming_blueprint = Blueprint('streaming', __name__)

# Streaming Servers Configuration
# These are popular movie/TV streaming APIs and scrapers
STREAMING_SERVERS = {
    'multi': {
        'name': 'Multi-Server Finder',
        'api': 'https://api.consumet.org',
        'enabled': True,
        'type': 'api'
    },
    'fmovies': {
        'name': 'FMovies',
        'api': 'https://api.consumet.org/movies/fmovies',
        'enabled': True,
        'type': 'api'
    },
    'gogoanime': {
        'name': 'GogoAnime',
        'api': 'https://api.consumet.org/anime/gogoanime',
        'enabled': True,
        'type': 'api'
    },
    'zoro': {
        'name': 'Zoro',
        'api': 'https://api.consumet.org/anime/zoro',
        'enabled': True,
        'type': 'api'
    },
    'crunchyroll': {
        'name': 'Crunchyroll',
        'api': 'https://api.consumet.org/anime/crunchyroll',
        'enabled': True,
        'type': 'api'
    },
    'flixhq': {
        'name': 'FlixHQ',
        'api': 'https://api.consumet.org/movies/flixhq',
        'enabled': True,
        'type': 'api'
    },
    'vidcloud': {
        'name': 'VidCloud',
        'api': 'https://api.consumet.org/movies/vidcloud',
        'enabled': True,
        'type': 'api'
    },
    'vidsrc': {
        'name': 'VidSrc',
        'api': 'https://vidsrc.xyz',
        'enabled': True,
        'type': 'embed'
    },
    'smashystream': {
        'name': 'SmashyStream',
        'api': 'https://api.smashystream.com',
        'enabled': True,
        'type': 'api'
    },
    '2embed': {
        'name': '2Embed',
        'api': 'https://www.2embed.to',
        'enabled': True,
        'type': 'embed'
    }
}

# Consumet API base URL
CONSUMET_API = 'https://api.consumet.org'

@streaming_blueprint.route('/stream/<media_type>/<int:tmdb_id>')
def get_streaming_servers(media_type, tmdb_id):
    """Get available streaming servers for a movie or TV show."""
    try:
        # Try Consumet API first (most reliable)
        streams = fetch_consumet_streams(media_type, tmdb_id)

        if streams:
            return jsonify({
                'success': True,
                'streams': streams,
                'media_type': media_type,
                'tmdb_id': tmdb_id
            })

        # Fallback to direct embed links
        streams = generate_embed_links(media_type, tmdb_id)

        return jsonify({
            'success': True,
            'streams': streams,
            'media_type': media_type,
            'tmdb_id': tmdb_id
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@streaming_blueprint.route('/stream/<media_type>/<int:tmdb_id>/<server>')
def get_stream_embed(media_type, tmdb_id, server):
    """Get embed URL for a specific streaming server."""
    try:
        # Get the server configuration
        server_config = STREAMING_SERVERS.get(server)
        if not server_config or not server_config.get('enabled'):
            return jsonify({'success': False, 'error': 'Server not available'}), 404

        # Generate embed URL based on server type
        if server_config['type'] == 'api':
            # For API-based servers, fetch the stream info
            stream_info = fetch_stream_from_api(server, media_type, tmdb_id)
            if stream_info:
                return jsonify({
                    'success': True,
                    'embed_url': stream_info.get('url'),
                    'server': server_config['name'],
                    'quality': stream_info.get('quality', 'HD')
                })
        else:
            # For embed-based servers, generate direct URL
            embed_url = generate_embed_url(server, media_type, tmdb_id)
            return jsonify({
                'success': True,
                'embed_url': embed_url,
                'server': server_config['name']
            })

        return jsonify({'success': False, 'error': 'Could not generate stream'}), 404
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@streaming_blueprint.route('/watch/<media_type>/<int:tmdb_id>')
def watch_page(media_type, tmdb_id):
    """Render the watch page with streaming options."""
    try:
        # Get media details
        from src.blueprints.movies import TMDB_API_URL, TMDB_IMAGE_BASE_URL
        import os

        api_key = os.environ.get('TMDB_API_KEY')

        # Fetch media details from TMDB
        params = {'api_key': api_key, 'language': 'en-US'}
        details_url = f"{TMDB_API_URL}/{media_type}/{tmdb_id}"
        response = requests.get(details_url, params=params)

        if response.status_code == 200:
            media_data = response.json()
            media_info = {
                'tmdb_id': tmdb_id,
                'media_type': media_type,
                'title': media_data.get('title') if media_type == 'movie' else media_data.get('name'),
                'poster_path': media_data.get('poster_path'),
                'backdrop_path': media_data.get('backdrop_path'),
                'overview': media_data.get('overview'),
                'release_date': media_data.get('release_date') if media_type == 'movie' else media_data.get('first_air_date'),
                'vote_average': media_data.get('vote_average'),
                'imdb_id': None
            }

            # Get IMDb ID
            external_ids_url = f"{TMDB_API_URL}/{media_type}/{tmdb_id}/external_ids"
            external_response = requests.get(external_ids_url, params={'api_key': api_key})
            if external_response.status_code == 200:
                media_info['imdb_id'] = external_response.json().get('imdb_id')

            # Get available streaming servers
            streams = fetch_consumet_streams(media_type, tmdb_id)
            if not streams:
                streams = generate_embed_links(media_type, tmdb_id)

            return render_template('watch.html',
                                 media=media_info,
                                 streams=streams,
                                 tmdb_image_base_url=TMDB_IMAGE_BASE_URL,
                                 streaming_servers=STREAMING_SERVERS)

        return render_template('watch.html', error="Media not found")
    except Exception as e:
        return render_template('watch.html', error=str(e))

def fetch_consumet_streams(media_type, tmdb_id):
    """Fetch streaming links from Consumet API."""
    try:
        # Consumet uses different endpoints for movies and anime
        if media_type == 'movie':
            endpoint = f"{CONSUMET_API}/movies/flixhq/info/{tmdb_id}"
        elif media_type == 'tv':
            endpoint = f"{CONSUMET_API}/movies/flixhq/info/{tmdb_id}"
        else:
            return []

        response = requests.get(endpoint)
        if response.status_code == 200:
            data = response.json()
            streams = []

            # Extract streaming sources
            if 'sources' in data:
                for source in data['sources']:
                    streams.append({
                        'server': 'flixhq',
                        'name': 'FlixHQ',
                        'url': source.get('url'),
                        'quality': source.get('quality', 'HD'),
                        'is_m3u8': source.get('isM3U8', False),
                        'type': 'direct'
                    })

            # Also try other Consumet providers
            for provider in ['fmovies', 'vidcloud']:
                try:
                    provider_endpoint = f"{CONSUMET_API}/movies/{provider}/info/{tmdb_id}"
                    provider_response = requests.get(provider_endpoint)
                    if provider_response.status_code == 200:
                        provider_data = provider_response.json()
                        if 'sources' in provider_data:
                            for source in provider_data['sources']:
                                streams.append({
                                    'server': provider,
                                    'name': provider.upper(),
                                    'url': source.get('url'),
                                    'quality': source.get('quality', 'HD'),
                                    'is_m3u8': source.get('isM3U8', False),
                                    'type': 'direct'
                                })
                except:
                    continue

            return streams

        return []
    except Exception as e:
        print(f"Error fetching Consumet streams: {e}")
        return []

def fetch_stream_from_api(server, media_type, tmdb_id):
    """Fetch stream info from a specific API server."""
    try:
        server_config = STREAMING_SERVERS.get(server)
        if not server_config:
            return None

        # For Consumet-based APIs
        if 'consumet' in server_config.get('api', ''):
            if media_type == 'movie':
                endpoint = f"{server_config['api']}/info/{tmdb_id}"
            else:
                endpoint = f"{server_config['api']}/info/{tmdb_id}"

            response = requests.get(endpoint)
            if response.status_code == 200:
                data = response.json()
                if 'sources' in data and data['sources']:
                    # Return the first available source
                    return {
                        'url': data['sources'][0].get('url'),
                        'quality': data['sources'][0].get('quality', 'HD')
                    }

        return None
    except Exception as e:
        print(f"Error fetching from {server}: {e}")
        return None

def generate_embed_links(media_type, tmdb_id):
    """Generate direct embed links for various streaming services."""
    streams = []

    # Get IMDb ID from TMDB (we'll need to fetch it)
    try:
        api_key = os.environ.get('TMDB_API_KEY')
        from src.blueprints.movies import TMDB_API_URL

        external_ids_url = f"{TMDB_API_URL}/{media_type}/{tmdb_id}/external_ids"
        params = {'api_key': api_key}
        response = requests.get(external_ids_url, params=params)

        if response.status_code == 200:
            imdb_id = response.json().get('imdb_id', '').replace('tt', '')

            # Generate embed links for various services
            embed_services = [
                {
                    'server': 'vidsrc',
                    'name': 'VidSrc',
                    'url': f'https://vidsrc.xyz/embed/movie/{tmdb_id}',
                    'type': 'embed'
                },
                {
                    'server': '2embed',
                    'name': '2Embed',
                    'url': f'https://www.2embed.to/embed/{tmdb_id}?z={imdb_id}',
                    'type': 'embed'
                },
                {
                    'server': 'superembed',
                    'name': 'SuperEmbed',
                    'url': f'https://multiembed.mov/direct.php?video_id={imdb_id}&tmdb={tmdb_id}',
                    'type': 'embed'
                },
                {
                    'server': 'embedme',
                    'name': 'EmbedMe',
                    'url': f'https://embedme.to/movie/{tmdb_id}',
                    'type': 'embed'
                },
                {
                    'server': 'streamtape',
                    'name': 'StreamTape',
                    'url': f'https://streamtape.com/e/{imdb_id}',
                    'type': 'embed'
                }
            ]

            streams.extend(embed_services)
    except Exception as e:
        print(f"Error generating embed links: {e}")

    return streams

def generate_embed_url(server, media_type, tmdb_id):
    """Generate a direct embed URL for a specific server."""
    try:
        api_key = os.environ.get('TMDB_API_KEY')
        from src.blueprints.movies import TMDB_API_URL

        # Get IMDb ID
        imdb_id = ''
        try:
            external_ids_url = f"{TMDB_API_URL}/{media_type}/{tmdb_id}/external_ids"
            params = {'api_key': api_key}
            response = requests.get(external_ids_url, params=params)
            if response.status_code == 200:
                imdb_id = response.json().get('imdb_id', '').replace('tt', '')
        except:
            pass

        # Server-specific URL patterns
        if server == 'vidsrc':
            return f'https://vidsrc.xyz/embed/movie/{tmdb_id}'
        elif server == '2embed':
            return f'https://www.2embed.to/embed/{tmdb_id}?z={imdb_id}'
        elif server == 'superembed':
            return f'https://multiembed.mov/direct.php?video_id={imdb_id}&tmdb={tmdb_id}'
        elif server == 'flixhq':
            return f'https://flixhq.to/movie/watch-{tmdb_id}'
        elif server == 'fmovies':
            return f'https://fmovies.to/movie/{imdb_id}'
        elif server == 'gogoanime':
            return f'https://gogoanime.to/watch/{tmdb_id}'
        else:
            return None
    except Exception as e:
        print(f"Error generating embed URL: {e}")
        return None
