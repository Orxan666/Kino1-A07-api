from rest_framework import serializers
from .models import Studio, Genre, Movie, MovieImage


class MovieImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = MovieImage
        fields = '__all__'


# ---- 1-ci səviyyə: Studio/Genre daxilində göstəriləcək Movie versiyası ----
# Bu, studio/genres-i YENƏ nested göstərir, amma bir addım aşağı səviyyədə dayanır
class MovieForStudioGenreSerializer(serializers.ModelSerializer):
    movie_images = MovieImageSerializer(many=True, read_only=True, source='movieimage_set')

    class Meta:
        model = Movie
        fields = ['id', 'title', 'imdb', 'duration', 'local',
                  'release', 'updated', 'created', 'movie_images']
        # studio və genres burda BİLƏRƏKDƏN yoxdur -> dövrün qarşısı alınır


class StudioSerializer(serializers.ModelSerializer):
    movies = MovieForStudioGenreSerializer(many=True, read_only=True)

    class Meta:
        model = Studio
        fields = '__all__'


class GenreSerializer(serializers.ModelSerializer):
    movies = MovieForStudioGenreSerializer(many=True, read_only=True)

    class Meta:
        model = Genre
        fields = '__all__'


# ---- 2-ci səviyyə: Əsas Movie serializer — TAM detallı studio + genres ----
class MovieSerializer(serializers.ModelSerializer):
    studio = StudioSerializer(read_only=True)
    genres = GenreSerializer(many=True, read_only=True)

    studio_id = serializers.IntegerField(write_only=True)
    genres_ids = serializers.ListField(write_only=True, source='genres')

    movie_images = MovieImageSerializer(many=True, read_only=True, source='movieimage_set')

    class Meta:
        model = Movie
        fields = '__all__'