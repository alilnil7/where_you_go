from django.db import models


class Place(models.Model):
    title = models.CharField(max_length=200, verbose_name="Название")
    short_description = models.TextField(blank=True, verbose_name="Краткое описание")
    long_description = models.TextField(blank=True, verbose_name="Подробное описание")
    latitude = models.FloatField(verbose_name="Широта")
    longitude = models.FloatField(verbose_name="Долгота")

    def __str__(self):
        return self.title


class Image(models.Model):
    place = models.ForeignKey(Place, on_delete=models.CASCADE, related_name='images', verbose_name="Место")
    image = models.ImageField(upload_to='places_images/', verbose_name="Фото")
    position = models.PositiveIntegerField(default=0, verbose_name="Порядок")

    class Meta:
        ordering = ['position']

    def __str__(self):
        return f"{self.place.title} - {self.position}"


