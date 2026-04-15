from django.db import models

# Create your models here.
class Director(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Movie(models.Model):
    name = models.CharField(max_length=100)
    movie_id = models.CharField(max_length=100, unique=True)
    release_date = models.DateField()
    box_office_collection_in_crores = models.FloatField()
    director = models.ForeignKey(Director, on_delete=models.CASCADE, related_name='movies')

    def __str__(self):
        return self.name



class Actor(models.Model):
    actor_id = models.CharField(max_length=100, unique=True)
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name

class Cast(models.Model):
    actor = models.ForeignKey(Actor, on_delete=models.CASCADE, related_name='casts')
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE, related_name='casts')
    role = models.CharField(max_length=50)
    is_debut_movie = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.actor.name} - {self.movie.name} - {self.role}"

class Rating(models.Model):
    rating_one_count = models.IntegerField(default=0)
    rating_two_count = models.IntegerField(default=0)
    rating_three_count = models.IntegerField(default=0)
    rating_four_count = models.IntegerField(default=0)
    rating_five_count = models.IntegerField(default=0)
    movie = models.OneToOneField(Movie, on_delete=models.CASCADE, related_name='rating')

    def __str__(self):
        return (
            f"{self.movie.name}: "
            f"1★×{self.rating_one_count} "
            f"2★×{self.rating_two_count} "
            f"3★×{self.rating_three_count} "
            f"4★×{self.rating_four_count} "
            f"5★×{self.rating_five_count}"
        )