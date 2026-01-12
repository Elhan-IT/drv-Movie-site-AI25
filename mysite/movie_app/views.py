

from .models import (
    UserProfile, Director, Actor, Genre, Movie, MovieMoments,
    MovieLanguage, Review, Country, Favorite, FavoriteItem
)

from .serializers import (
    UserProfileSerializer,
    DirectorListSerializer,
    DirectorDetailSerializer,
    ActorListSerializer,
    ActorDetailSerializer,
    GenreSerializer,
    CountrySerializer,
    MovieListSerializer,
    MovieDetailSerializer,
    MovieMomentsSerializer,
    MovieLanguageSerializer,
    ReviewSerializer,
    FavoriteSerializer,
    FavoriteItemSerializer,
)
from rest_framework import viewsets, generics, permissions
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter
from .filter import MovieFilter
from .pagination import MoviePagination
from .pagination import CheckMovieStatus

class UserProfileViewSet(viewsets.ModelViewSet):
    queryset = UserProfile.objects.all()
    serializer_class = UserProfileSerializer
    permissions_classes = [permissions.IsAuthenticatedOrReadOnly]

class DirectorListViewSet(generics.ListCreateAPIView):
    queryset = Director.objects.all()
    serializer_class = DirectorListSerializer
    permissions_classes = [permissions.IsAuthenticatedOrReadOnly]


class DirectorDetailViewSet(generics.RetrieveUpdateDestroyAPIView):
    queryset = Director.objects.all()
    serializer_class = DirectorDetailSerializer
    permissions_classes = [permissions.IsAuthenticatedOrReadOnly]


class ActorListViewSet(generics.ListCreateAPIView):
    queryset = Actor.objects.all()
    serializer_class = ActorListSerializer
    permissions_classes = [permissions.IsAuthenticatedOrReadOnly]

class ActorDetailViewSet(generics.RetrieveUpdateDestroyAPIView):
    queryset = Actor.objects.all()
    serializer_class = ActorDetailSerializer
    permissions_classes = [permissions.IsAuthenticatedOrReadOnly]



class GenreViewSet(viewsets.ModelViewSet):
    queryset = Genre.objects.all()
    serializer_class = GenreSerializer
    permissions_classes = [permissions.IsAuthenticatedOrReadOnly]

class CountryViewSet(viewsets.ModelViewSet):
    queryset = Country.objects.all()
    serializer_class = CountrySerializer


class MovieListViewSet(generics.ListCreateAPIView):
    queryset = Movie.objects.all()
    serializer_class = MovieListSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    search_fields = ['movie_name']
    ordering_fields = ['created_at']
    filterset_class = MovieFilter
    pagination_class = MoviePagination
    permissions_classes = [permissions.IsAuthenticatedOrReadOnly, CheckMovieStatus]

class MovieDetailViewSet(generics.RetrieveUpdateDestroyAPIView):
    queryset = Movie.objects.all()
    serializer_class = MovieDetailSerializer
    permissions_classes = [permissions.IsAuthenticatedOrReadOnly]


class MovieMomentsViewSet(viewsets.ModelViewSet):
    queryset = MovieMoments.objects.all()
    serializer_class = MovieMomentsSerializer
    permissions_classes = [permissions.IsAuthenticatedOrReadOnly]

class MovieLanguageViewSet(viewsets.ModelViewSet):
    queryset = MovieLanguage.objects.all()
    serializer_class = MovieLanguageSerializer
    permissions_classes = [permissions.IsAuthenticatedOrReadOnly]

class ReviewListViewSet(generics.CreateAPIView):
    queryset = Review.objects.all()
    serializer_class = ReviewSerializer
    permissions_classes = [permissions.IsAuthenticatedOrReadOnly]


class ReviewDetailViewSet(generics.RetrieveUpdateDestroyAPIView):
    queryset = Review.objects.all()
    serializer_class = ReviewSerializer
    permissions_classes = [permissions.IsAuthenticatedOrReadOnly]



class FavoriteViewSet(viewsets.ModelViewSet):
    queryset = Favorite.objects.all()
    serializer_class = FavoriteSerializer
    permissions_classes = [permissions.IsAuthenticatedOrReadOnly]

class FavoriteItemViewSet(viewsets.ModelViewSet):
    queryset = FavoriteItem.objects.all()
    serializer_class = FavoriteItemSerializer
    permissions_classes = [permissions.IsAuthenticatedOrReadOnly]