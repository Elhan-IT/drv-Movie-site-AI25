from django.urls import path, include
from rest_framework import routers

from .views import (
    UserProfileViewSet, DirectorListViewSet, DirectorDetailSerializer, ActorListViewSet, ActorDetailViewSet, GenreViewSet,
    CountryViewSet, MovieListViewSet, MovieDetailViewSet, MovieMomentsViewSet, MovieLanguageViewSet,
    ReviewListViewSet, ReviewDetailViewSet, FavoriteViewSet, FavoriteItemViewSet
)

router = routers.SimpleRouter()
router.register(prefix='user_profile', viewset=UserProfileViewSet, basename='user_profile')


router.register(prefix='genre', viewset=GenreViewSet, basename='genre')
router.register(prefix='country', viewset=CountryViewSet, basename='country')

router.register(prefix='movie_moments', viewset=MovieMomentsViewSet, basename='movie_moments')
router.register(prefix='movie_language', viewset=MovieLanguageViewSet, basename='movie_language')

router.register(prefix='favorite', viewset=FavoriteViewSet, basename='favorite')
router.register(prefix='favorite_item', viewset=FavoriteItemViewSet, basename='favorite_item')

urlpatterns = [
    path('', include(router.urls)),
    path('movie/', MovieListViewSet.as_view(), name='movie-list'),
    path('movie/<int:pk>/', MovieDetailViewSet.as_view(), name='movie-detail'),
    path('director/', DirectorListViewSet.as_view(), name='director-list'),
    path('director/<int:pk>/', MovieDetailViewSet.as_view(), name='director-detail'),
    path('actor/', ActorListViewSet.as_view(), name='actor-list'),
    path('actor/<int:pk>/', ActorDetailViewSet.as_view(), name='actor-detail'),
    path('review/', ReviewListViewSet.as_view(), name='review-list'),
    path('review/<int:pk>/', ReviewDetailViewSet.as_view(), name='review-detail'),
]

