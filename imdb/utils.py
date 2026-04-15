from django.db.models import Avg, Q 

def populate_database(
        actors_list, movies_list, directors_list, movie_rating_list):
    """
    :param actors_list:[
        {
            "actor_id": "actor_1",
            "name": "Actor 1"
        }
    ]
    :param movies_list: [
        {
            "movie_id": "movie_1",
            "name": "Movie 1",
            "actors": [
                {
                    "actor_id": "actor_1",
                    "role": "hero",
                    "is_debut_movie": False
                }
            ],
            "box_office_collection_in_crores": "12.3",
            "release_date": "2020-3-3",
            "director_name": "Director 1"
        }
    ]
    :param directors_list: [
        "Director 1"
    ]
    :param movie_rating_list: [
        {
            "movie_id": "movie_1",
            "rating_one_count": 4,
            "rating_two_count": 4,
            "rating_three_count": 4,
            "rating_four_count": 4,
            "rating_five_count": 4
        }
    ]
    )
    """

    for actor in actors_list:
        Actor.objects.create(actor_id=actor['actor_id'], name=actor['name'])

    for movie in movies_list:
        Movie.objects.create(movie_id=movie['movie_id'], name=movie['name'], release_date=movie['release_date'], box_office_collection_in_crores=movie['box_office_collection_in_crores'], director=Director.objects.get(name=movie['director_name']))

    for director in directors_list:
        Director.objects.create(name=director)

    for movie_rating in movie_rating_list:
        Rating.objects.create(movie=Movie.objects.get(movie_id=movie_rating['movie_id']), rating_one_count=movie_rating['rating_one_count'], rating_two_count=movie_rating['rating_two_count'], rating_three_count=movie_rating['rating_three_count'], rating_four_count=movie_rating['rating_four_count'], rating_five_count=movie_rating['rating_five_count'])


def get_no_of_distinct_movies_actor_acted(actor_id):
    movies = Movie.objects.filter(casts__actor__actor_id=actor_id).distinct()
    return movies.count()

    """
    :param actor_id: 'actor_1'
    :return:
    Number of movies he/she acted
	Sample Output: 4
    """

def get_movies_directed_by_director(director_obj):

    movies = Movie.objects.filter(director=director_obj)
    return movies

    """
    :param director_obj: <Director: Director 1>
    :return:
    List of movie objects
    Sample Output: [<Movie: movie_1_obj>, <Movie: movie_2_obj>]
    """

def get_average_rating_of_movie(movie_obj):
    rating = Rating.objects.get(movie=movie_obj)
    total_rating = rating.rating_one_count * 1 + rating.rating_two_count * 2 + rating.rating_three_count * 3 + rating.rating_four_count * 4 + rating.rating_five_count * 5
    total_count = rating.rating_one_count + rating.rating_two_count + rating.rating_three_count + rating.rating_four_count + rating.rating_five_count
    return total_rating / total_count

    """
    :param movie_obj: <Movie: movie_1>
    :return:
    Average Rating
    Sample Output: 4.5
    """

def delete_movie_rating(movie_obj):
    rating = Rating.objects.get(movie=movie_obj)
    rating.delete()
    return True
    """
    :param movie_obj: <Movie: movie_1>
    :return:
    """



def get_all_actor_objects_acted_in_given_movies(movie_objs):
    actors = Actor.objects.filter(casts__movie__in=movie_objs).distinct()
    return actors

    """
    :param movie_objs: [<Movie: movie_1>, <Movie: movie_2>, ..]
    :return:
    List of actor objects
    Sample Output: [<Actor: actor_1>, <Actor: actor_2>, ..]
    """


def update_director_for_given_movie(movie_obj, director_obj):
    movie_obj.director = director_obj
    movie_obj.save()
    return True

    """
    :param movie_obj: <Movie movie_1>
    :param director_obj: <Director: Director 1>
    :return:
    """

def get_distinct_movies_acted_by_actor_whose_name_contains_john():
    movies = Movie.objects.filter(casts__actor__name__icontains='john').distinct()
    return movies
    """
    :return:
    movie_objs: [<Movie movie_1>, <Movie movie_2>, ..]
    """

def remove_all_actors_from_given_movie(movie_obj):
    Cast.objects.filter(movie=movie_obj).delete()
    return True
    """
    :param movie_obj: <Movie: movie_1>
    :return:
    """

def get_all_rating_objects_for_given_movies(movie_objs):
    ratings = Rating.objects.filter(movie__in=movie_objs)
    return ratings

    """
    :param movie_objs: [<Movie: movie_1>, <Movie: movie_2>, <Movie: movie_3>,..]
    :return:
    rating_objs: [<Rating: rating_1>, <Rating: rating_2>, ..]
    """
    
def get_movies_by_given_movie_names(movie_names):
    movies = Movie.objects.filter(name__in=movie_names)
    return movies

        """
        :return:
        [{
            "movie_id": 1,
            "name": "Titanic",
            "cast": [
                {
                    "actor": {
                        "name": "Kate Winslet",
                        "actor_id": 1
                    },
                    "role": "Lead Actress",
                    "is_debut_movie": False
                }
            ],
            "box_office_collection_in_crores": "218.7",
            "release_date": "1997-11-18",
            "director_name": "James Cameron",
            "average_rating": 4.9,
            "total_number_of_ratings": 1000
        }]
        """


def get_movies_released_in_summer_in_given_years():
    movies = Movie.objects.filter(release_date__month__in=[6, 7, 8])
    return movies
        """
        :return: movie dict as in task 1
        """


def get_movie_names_with_actor_name_ending_with_smith():
    movies = Movie.objects.filter(casts__actor__name__endswith='smith')
    return movies
    """
    :return:
    ["The Pursuit of Happyness", "Aladdin"] 
    """


def get_movie_names_with_ratings_in_given_range():
    
    movies = Movie.objects.filter(rating__rating_five_count__lte=1000, rating__rating_five_count__gte=3000)
    return movies.values_list('name', flat=True)
    """
    Get the list of movie names which have at least 1000 five star ratings & at most 3000 five star ratings
    :return:
    ["Avengers, End Game", "The Iron Man, Part 3"]
    """

def get_movie_names_with_ratings_above_given_minimum():
    given_minimum = Q(rating__rating_five_count__gte=500) | Q(rating__rating_four_count__gte=1000) | Q(rating__rating_three_count__gte=2000) | Q(rating__rating_two_count__gte=4000) | Q(rating__rating_one_count__gte=8000)
    movies = Movie.objects.filter(release_date__year__gte=2000, given_minimum)
    return movies.values_list('name', flat=True)
  """
  :return:["Avengers, End Game", "The Iron Man, Part 3"]
  """


def get_movie_directors_in_given_year():
    directors = Director.objects.filter(movies__release_date__year=2000)
    return directors.values_list('name', flat=True)
  """
  :return:
  ["Trivikram Srinivas"]
  """


def get_actor_names_debuted_in_21st_century():
    actors = Actor.objects.filter(casts__movie__release_date__year__gte=2000)
    return actors.values_list('name', flat=True)
    """
    :return:
    ["VD"]
    """
def get_director_names_containing_big_as_well_as_movie_in_may():
    directors = Director.objects.filter(movies__name__icontains='big', movies__release_date__month=5)
    return directors.values_list('name', flat=True)
    """
    :return:
    ["James Cameron"]
    """

def reset_ratings_for_movies_in_this_year():
    movies = Movie.objects.filter(release_date__year=2000).update(rating__rating_five_count=0, rating__rating_four_count=0, rating__rating_three_count=0, rating__rating_two_count=0, rating__rating_one_count=0)
    return True
	"""
    """