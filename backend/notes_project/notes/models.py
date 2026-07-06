from django.db import models


# Create your models here.
class Details(models.Model):
    username = models.CharField(
        max_length=50,
        primary_key=True,
    )
    birth_year = models.IntegerField()
    tasks_days = models.IntegerField()

    def __str__(self):
        return self.username


class Notes(models.Model):
    person = models.ForeignKey(Details, on_delete=models.CASCADE, related_name="notes")
    title = models.CharField(max_length=50)
    body = models.TextField(max_length=400)

    def __str__(self):
        return self.title
