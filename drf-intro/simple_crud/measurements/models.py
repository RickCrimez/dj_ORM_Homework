from django.db import models


class Sensor(models.Model):
    """описание датчика."""
    id = models.BigAutoField(primary_key=True)
    name = models.TextField(verbose_name='Название датчика')
    description = models.TextField(verbose_name='Описание датчика')
    image = models.ImageField(upload_to='sensors/%Y/%m/%d/',
        blank=True,
        null=True,
        verbose_name='Изображение датчика')
    created_at = models.DateTimeField(
        auto_now_add=True
    )
    updated_at = models.DateTimeField(
        auto_now=True
    )


class Measurement(models.Model):
    """Измерение температуры на объекте."""
    id = models.BigAutoField(primary_key=True)
    sensor = models.ForeignKey(Sensor, on_delete=models.CASCADE,
                              related_name='measurements',verbose_name='Название датчика')
    temperature = models.FloatField(verbose_name='Значение датчика')

    created_at = models.DateTimeField(
        auto_now_add=True
    )
    updated_at = models.DateTimeField(
        auto_now=True
    )
