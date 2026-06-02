from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods
import json
from .models import Favourite


@csrf_exempt
@require_http_methods(["POST"])
def add_favourite(request):
    """Add a movie to user's favourites"""
    data = json.loads(request.body)
    
    favourite = Favourite.objects.create(
        user_email=data['user_email'],
        movie_id=data['movie_id'],
        movie_title=data['movie_title'],
        movie_poster=data.get('movie_poster', '')
    )
    
    return JsonResponse({
        'success': True,
        'message': f"Added {favourite.movie_title} to favourites",
        'id': favourite.id
    })


@require_http_methods(["GET"])
def get_favourites(request):
    """Get all favourites for a user"""
    email = request.GET.get('email')
    
    favourites = Favourite.objects.filter(user_email=email).order_by('-added_at')
    
    data = [{
        'id': f.id,
        'movie_id': f.movie_id,
        'movie_title': f.movie_title,
        'movie_poster': f.movie_poster,
        'added_at': f.added_at.isoformat()
    } for f in favourites]
    
    return JsonResponse({'favourites': data, 'count': len(data)})


@csrf_exempt
@require_http_methods(["DELETE"])
def remove_favourite(request, favourite_id):
    """Remove a favourite by ID"""
    try:
        favourite = Favourite.objects.get(id=favourite_id)
        movie_title = favourite.movie_title
        favourite.delete()
        return JsonResponse({
            'success': True,
            'message': f"Removed {movie_title} from favourites"
        })
    except Favourite.DoesNotExist:
        return JsonResponse({
            'success': False,
            'error': 'Favourite not found'
        }, status=404)