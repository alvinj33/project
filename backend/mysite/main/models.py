from django.conf import settings
from django.db import models


class Author(models.Model):
    name = models.CharField(max_length=140)
    slug = models.SlugField(unique=True)
    life_dates = models.CharField(max_length=40, blank=True)
    description = models.TextField()
    image_filename = models.CharField(max_length=100, blank=True)
    sort_order = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ["sort_order", "name"]

    def __str__(self):
        return self.name


class Work(models.Model):
    author = models.ForeignKey(Author, on_delete=models.CASCADE, related_name="works")
    title = models.CharField(max_length=200)
    source_url = models.URLField()
    source_name = models.CharField(max_length=140)
    citation = models.TextField()
    sort_order = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ["sort_order", "title"]

    def __str__(self):
        return f"{self.title} — {self.author.name}"


class ReadingListItem(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="reading_list")
    work = models.ForeignKey(Work, on_delete=models.CASCADE, related_name="saved_by")
    added_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-added_at"]
        constraints = [
            models.UniqueConstraint(fields=["user", "work"], name="unique_user_saved_work"),
        ]

    def __str__(self):
        return f"{self.user} saved {self.work}"
