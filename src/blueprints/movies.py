import os
from flask import Blueprint, render_template, request

import requests

movies_blueprint = Blueprint('movies', __name__)

# TMDB API Configuration
TMDB_API_URL = 'https://api.themoviedb.org/3'
TMDB_IMAGE_BASE_URL = 'https://image.tmdb.org/t/p'

def _get_tmdb_api_key():
    """Get TMDB API key from environment."""
    return os.environ.get('TMDB_API_KEY')

@movies_blueprint.route('/')
def index():
    """Home page - show popular movies and TV shows."""
    api_key = _get_tmdb_api_key()
    if not api_key:
        return render_template('index.html', error="Please set TMDB_API_KEY in .env",
                               tmdb_image_base_url=TMDB_IMAGE_BASE_URL, popular_media=[])

    params = {'api_key': api_key, 'language': 'en-US'}
    popular_movies = []
    popular_tv = []
    try:
        movies_response = requests.get(f"{TMDB_API_URL}/trending/movie/week", params=params, timeout=10)
        popular_movies = movies_response.json().get('results', []) if movies_response.status_code == 200 else []
        for movie in popular_movies:
            movie['media_type'] = 'movie'
            movie['image_url'] = f"{TMDB_IMAGE_BASE_URL}/w500"

        tv_response = requests.get(f"{TMDB_API_URL}/trending/tv/week", params=params, timeout=10)
        popular_tv = tv_response.json().get('results', []) if tv_response.status_code == 200 else []
        for show in popular_tv:
            show['media_type'] = 'tv'
            show['image_url'] = f"{TMDB_IMAGE_BASE_URL}/w500"
    except requests.RequestException:
        return render_template("index.html", error="Could not reach TMDB. Check your connection/API key.",
                               tmdb_image_base_url=TMDB_IMAGE_BASE_URL, popular_media=[])

    return render_template("index.html", popular_media=popular_movies + popular_tv,
                           tmdb_image_base_url=TMDB_IMAGE_BASE_URL)


@movies_blueprint.route('/trending')
def trending():
    """Trending page (same as home)."""
    return index()


@movies_blueprint.route('/search')
def search():
    """Search for movies or TV shows."""
    api_key = _get_tmdb_api_key()

    if not api_key:
        return render_template('index.html', error="Please set TMDB_API_KEY in .env",
                             tmdb_image_base_url=TMDB_IMAGE_BASE_URL)

    query = request.args.get('q')
    media_type = request.args.get('type', 'movie')
    page = int(request.args.get('page', 1))
    page_size = int(request.args.get('page_size', 20))
    genre_id = request.args.get('genre_id')
    year = request.args.get('year')
    vote_average_gte = request.args.get('vote_average_gte')

    params = {'api_key': api_key, 'query': query, 'page': page}
    if genre_id:
        params['with_genres'] = genre_id
    if year:
        params['primary_release_year'] = year
    if vote_average_gte:
        params['vote_gte'] = vote_average_gte

    search_url = f"{TMDB_API_URL}/search/{media_type}"
    response = requests.get(search_url, params=params)

    if response.status_code == 200:
        data = response.json()
        results = data.get('results', [])
        for item in results:
            item['media_type'] = media_type
            item['image_url'] = f"{TMDB_IMAGE_BASE_URL}/w500"
        return render_template("index.html", search_results=results, query=query,
                             media_type=media_type, tmdb_image_base_url=TMDB_IMAGE_BASE_URL,
                             popular_media=[], total_pages=data.get('total_pages', 1), current_page=page)
    else:
        return render_template("index.html", error="Could not fetch results. Please check the API key and try again.",
                             tmdb_image_base_url=TMDB_IMAGE_BASE_URL, popular_media=[])

@movies_blueprint.route('/details/<media_type>/<int:tmdb_id>')
def details(media_type, tmdb_id):
    """Get detailed information about a movie or TV show."""
    api_key = _get_tmdb_api_key()

    if not api_key:
        return render_template('details.html', error="API key not configured",
                             tmdb_image_base_url=TMDB_IMAGE_BASE_URL)

    params = {'api_key': api_key, 'language': 'en-US'}
    external_ids_params = {'api_key': api_key}

    media_data = None

    if media_type == 'movie':
        details_url = f"{TMDB_API_URL}/movie/{tmdb_id}"
        external_ids_url = f"{TMDB_API_URL}/movie/{tmdb_id}/external_ids"

        details_response = requests.get(details_url, params=params)
        external_ids_response = requests.get(external_ids_url, params=external_ids_params)

        if details_response.status_code == 200 and external_ids_response.status_code == 200:
            external_ids_data = external_ids_response.json()
            details_data = details_response.json()

            media_data = {
                'tmdb_id': tmdb_id,
                'imdb_id': external_ids_data.get('imdb_id'),
                'media_type': 'movie',
                'title': details_data.get('title'),
                'overview': details_data.get('overview'),
                'release_date': details_data.get('release_date'),
                'vote_average': details_data.get('vote_average'),
                'vote_count': details_data.get('vote_count'),
                'popularity': details_data.get('popularity'),
                'poster_path': details_data.get('poster_path'),
            }

    elif media_type == 'tv':
        details_url = f"{TMDB_API_URL}/tv/{tmdb_id}"
        external_ids_url = f"{TMDB_API_URL}/tv/{tmdb_id}/external_ids"

        details_response = requests.get(details_url, params=params)
        external_ids_response = requests.get(external_ids_url, params=external_ids_params)

        if details_response.status_code == 200 and external_ids_response.status_code == 200:
            details_data = details_response.json()
            external_ids_data = external_ids_response.json()
            seasons = details_data.get('seasons', [])

            # Filter out seasons with no episodes or season number 0 ("Specials")
            valid_seasons = [s for s in seasons if s.get('episode_count', 0) > 0 and s.get('season_number') != 0]

            media_data = {
                'tmdb_id': tmdb_id,
                'imdb_id': external_ids_data.get('imdb_id'),
                'media_type': 'tv',
                'title': details_data.get('name'),
                'overview': details_data.get('overview'),
                'first_air_date': details_data.get('first_air_date'),
                'release_date': details_data.get('first_air_date'),
                'vote_average': details_data.get('vote_average'),
                'vote_count': details_data.get('vote_count'),
                'popularity': details_data.get('popularity'),
                'poster_path': details_data.get('poster_path'),
                'seasons': valid_seasons
            }

    if media_data:
        # Add streaming info to media data
        media_data['streaming_available'] = True
        return render_template('details.html', media=media_data,
                             tmdb_image_base_url=TMDB_IMAGE_BASE_URL)
    else:
        return render_template('details.html', error="Could not find the required information for this selection.",
                             tmdb_image_base_url=TMDB_IMAGE_BASE_URL), 404