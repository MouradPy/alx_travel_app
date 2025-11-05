from rest_framework.decorators import api_view
from rest_framework.response import Response

@api_view(['GET'])
def listings_list(request):
    """
    Get all travel listings
    """
    return Response({
        "message": "Listings API is working!",
        "status": "success",
        "endpoints": {
            "swagger": "/swagger/",
            "admin": "/admin/",
            "api_root": "/api/listings/"
        }
    })