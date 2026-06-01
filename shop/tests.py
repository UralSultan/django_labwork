from decimal import Decimal

from django.test import TestCase
from django.urls import reverse

from .models import Category, Product


class MarketViewsTests(TestCase):
    def setUp(self):
        self.category = Category.objects.create(name='Laptops', description='Portable computers')
        self.product = Product.objects.create(
            name='ThinkPad',
            description='Reliable work laptop',
            category=self.category,
            price=Decimal('1200.50'),
            image_url='https://example.com/thinkpad.jpg',
        )

    def test_products_page_is_available_on_home_and_products_urls(self):
        for url in ('/', '/products'):
            response = self.client.get(url)

            self.assertEqual(response.status_code, 200)
            self.assertContains(response, 'ThinkPad')
            self.assertContains(response, 'Laptops')

    def test_product_detail_page_shows_full_information(self):
        response = self.client.get(reverse('product_detail', kwargs={'pk': self.product.pk}))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Reliable work laptop')
        self.assertContains(response, '$1200.50')

    def test_category_can_be_created(self):
        response = self.client.post(
            reverse('category_add'),
            {'name': 'Phones', 'description': 'Mobile phones'},
        )

        self.assertRedirects(response, reverse('categories'))
        self.assertTrue(Category.objects.filter(name='Phones').exists())

    def test_product_can_be_created_and_redirects_to_detail(self):
        response = self.client.post(
            reverse('product_add'),
            {
                'name': 'iPhone',
                'description': 'Smartphone',
                'category': self.category.pk,
                'price': '899.99',
                'image_url': 'https://example.com/iphone.jpg',
            },
        )

        product = Product.objects.get(name='iPhone')
        self.assertRedirects(response, reverse('product_detail', kwargs={'pk': product.pk}))

    def test_product_edit_redirects_to_updated_product(self):
        response = self.client.post(
            reverse('product_edit', kwargs={'pk': self.product.pk}),
            {
                'name': 'ThinkPad X1',
                'description': self.product.description,
                'category': self.category.pk,
                'price': '1300.00',
                'image_url': self.product.image_url,
            },
        )

        self.product.refresh_from_db()
        self.assertRedirects(response, reverse('product_detail', kwargs={'pk': self.product.pk}))
        self.assertEqual(self.product.name, 'ThinkPad X1')

    def test_empty_category_can_be_deleted(self):
        category = Category.objects.create(name='Accessories')

        response = self.client.post(reverse('category_delete', kwargs={'pk': category.pk}))

        self.assertRedirects(response, reverse('categories'))
        self.assertFalse(Category.objects.filter(pk=category.pk).exists())

# Create your tests here.
