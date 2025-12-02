from rest_framework import viewsets
from .models import Movie, Review, Director, Actor, UserProfile, Category
from django.http import HttpResponse
from .serializer import (
    MovieSerializer, ReviewSerializer,
    DirectorSerializer, ActorSerializer, UserProfileSerializer, CategorySerializer
)
from rest_framework.permissions import IsAuthenticatedOrReadOnly

class HomeViewSet(viewsets.ModelViewSet):
    queryset = Movie.objects.all()  # Assuming you want to list all movies in the home view
    serializer_class = MovieSerializer  # Use the MovieSerializer for the home view
    permission_classes = [IsAuthenticatedOrReadOnly]  # Allow read-only access for unauthenticated users

class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

class MovieViewSet(viewsets.ModelViewSet):
    queryset = Movie.objects.all()
    serializer_class = MovieSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

class ReviewViewSet(viewsets.ModelViewSet):
    queryset = Review.objects.all()
    serializer_class = ReviewSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

class DirectorViewSet(viewsets.ModelViewSet):
    queryset = Director.objects.all()
    serializer_class = DirectorSerializer

class ActorViewSet(viewsets.ModelViewSet):
    queryset = Actor.objects.all()
    serializer_class = ActorSerializer

class UserProfileViewSet(viewsets.ModelViewSet):
    queryset = UserProfile.objects.all()
    serializer_class = UserProfileSerializer


def home(request):
    return HttpResponse("Welcome to the Movie Review API!")
