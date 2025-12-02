from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import MovieViewSet, ReviewViewSet, DirectorViewSet, ActorViewSet, UserProfileViewSet, CategoryViewSet, HomeViewSet

router = DefaultRouter()
router.register(r'categories',CategoryViewSet)  # Assuming you have a CategoryViewSet
router.register(r'movies', MovieViewSet)
router.register(r'reviews', ReviewViewSet)
router.register(r'directors', DirectorViewSet)
router.register(r'actors', ActorViewSet)
router.register(r'userprofiles', UserProfileViewSet)
router.register(r'home', HomeViewSet)  # Removed as HomeViewSet is not defined



urlpatterns = [
    path('api/', include(router.urls)),
]

