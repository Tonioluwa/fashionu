from django.db import models


class Gallery(models.Model):
    title = models.CharField(max_length=100)
    image = models.ImageField(upload_to="gallery/")

    class Meta:
        ordering = ["-pk"]
        verbose_name_plural = "gallery images"

    def __str__(self):
        return self.title


class Contact(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField()
    context = models.TextField()

    class Meta:
        ordering = ["-pk"]

    def __str__(self):
        return f"{self.first_name} {self.last_name}".strip()
