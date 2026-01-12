from rest_framework import serializers
from .models import (UserProfile, Director, Actor, Genre, Movie, MovieMoments, MovieLanguage, Review, Country, Favorite,
                     FavoriteItem)


class UserProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['id', 'user_name',]  # Сериализует все поля модели UserProfile

class DirectorListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Director
        fields = ['id','director_name',]

class DirectorDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = Director
        fields = ['id', 'director_name', 'director_image', 'bio',]

class ActorListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Actor
        fields = ['id', 'actor_name']

class ActorDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = Actor
        fields = ['id', 'actor_name', 'actor_image', 'bio',]




class GenreSerializer(serializers.ModelSerializer):
        class Meta:
            model = Genre
            fields = '__all__'

class CountrySerializer(serializers.ModelSerializer):
    class Meta:
        model = Country
        fields = '__all__'

class MovieListSerializer(serializers.ModelSerializer):
    country = CountrySerializer(many=True)
    genre = GenreSerializer(many=True)
    get_avg_rating = serializers.SerializerMethodField()
    class Meta:
        model = Movie
        fields = ['id','movie_image', 'movie_name', 'get_avg_rating', 'created_at', 'country', 'genre']

    def get_avg_rating(self, obj):
        return obj.get_avg_rating()

class MovieMomentsSerializer(serializers.ModelSerializer):
    class Meta:
        model = MovieMoments
        fields = ['id']

class MovieLanguageSerializer(serializers.ModelSerializer):
    class Meta:
        model = MovieLanguage
        fields = ['id', 'language_name', 'movie_video' ]

class ReviewSimpleSerializer(serializers.ModelSerializer):
    user = UserProfileSerializer()
    class Meta:
        model = Review
        fields = ['id', 'user', 'comment', 'stars']

class ReviewSerializer(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields = ['id', 'movie', 'user', 'comment', 'stars']




class MovieDetailSerializer(serializers.ModelSerializer):
    country = CountrySerializer(many=True)
    genre = GenreSerializer(many=True)
    director = DirectorListSerializer(many=True)
    actor = ActorListSerializer(many=True)
    movie_language = MovieLanguageSerializer(read_only=True)
    movie_moments = MovieMomentsSerializer(read_only=True, many=True)
    review_movie = ReviewSerializer(read_only=True,many=True)
    get_avg_rating = serializers.SerializerMethodField()
    get_count_rating = serializers.SerializerMethodField()
    class Meta:
        model = Movie
        fields = ['id','movie_image', 'movie_name', 'get_avg_rating', 'get_count_rating', 'created_at', 'country', 'genre' 'director', 'actor', 'description',
                  'movie_time', 'type_quality', 'release_date', 'movie_language' 'review_movie']

    def get_avg_rating(self, obj):
        return obj.get_avg_rating()

    def get_count_rating(self, obj):
        return obj.get_count_rating()



class FavoriteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Favorite
        fields = '__all__'

class FavoriteItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = FavoriteItem
        fields = '__all__'
