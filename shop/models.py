from django.db import models
from django.urls import reverse


class Category(models.Model):
    name = models.CharField('Наименование', max_length=120, unique=True)
    description = models.TextField('Описание', blank=True)

    class Meta:
        verbose_name = 'Категория'
        verbose_name_plural = 'Категории'
        ordering = ['name']

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse('category_edit', kwargs={'pk': self.pk})


class Product(models.Model):
    name = models.CharField('Наименование', max_length=160)
    description = models.TextField('Описание', blank=True)
    category = models.ForeignKey(
        Category,
        on_delete=models.PROTECT,
        related_name='products',
        verbose_name='Категория',
    )
    created_at = models.DateTimeField('Дата и время добавления', auto_now_add=True)
    price = models.DecimalField('Стоимость', max_digits=10, decimal_places=2)
    image_url = models.URLField('Изображение')

    class Meta:
        verbose_name = 'Товар'
        verbose_name_plural = 'Товары'
        ordering = ['-created_at', 'name']

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse('product_detail', kwargs={'pk': self.pk})

# Create your models here.
