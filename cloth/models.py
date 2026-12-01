from django.db import models


class Buyer(models.Model):
    name = models.CharField(max_length=100, verbose_name='Имя покупателя')

    def __str__(self):
        return self.name


class Cloth(models.Model):
    name = models.CharField(max_length=100, verbose_name='Название вещи')
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='Цена')

    buyers = models.ManyToManyField(
        Buyer,
        related_name='clothes',
        verbose_name='Покупатели'
    )

    def __str__(self):
        return self.name


class Comment(models.Model):
    cloth = models.ForeignKey(
        Cloth,
        on_delete=models.CASCADE,
        related_name='comments'
    )
    text = models.TextField(verbose_name='Комментарий')
    rating = models.PositiveSmallIntegerField(verbose_name='Оценка')

    def __str__(self):
        return f'{self.cloth.name} — {self.rating}'


class ClothTag(models.Model):
    cloth = models.OneToOneField(
        Cloth,
        on_delete=models.CASCADE,
        related_name='tag'
    )
    barcode = models.CharField(max_length=100, unique=True, verbose_name='Штрихкод')

    def __str__(self):
        return self.barcode
