from django.test import TestCase
from django.core.exceptions import ValidationError
from .models import Category, Product



class ProductModelTest(TestCase):
    def setUp(self) -> None:
        self.category = Category.objects.create(name='Electronic')

    def test_create_product(self):
        product = Product.objects.create_product('Laptop', 1500.00, 10, self.category.id, None, 'Nothing')

        self.assertEqual(Product.objects.count(), 1)
        self.assertEqual(str(product), 'Laptop')
        self.assertEqual(product.price, 1500.00)
        self.assertEqual(product.stock, 10)
        self.assertEqual(product.description, 'Nothing')
        self.assertEqual(product.category, self.category)

    def test_price_cant_negative(self):
        product = Product.objects.create_product('Laptop', -1500.00, 10, self.category.id, None, 'Nothing')

        with self.assertRaises(ValidationError):
            product.full_clean()

    def test_unique_slug(self):
        product = Product.objects.create_product('Laptop', 1500.00, 10, self.category.id, None, 'Nothing')

        dup = Product.objects.create_product('Laptop', 1500.00, 10, self.category.id, None, 'Nothing')

        self.assertNotEqual(product.slug, dup.slug)

    def test_discount_greater_price(self):
        product = Product.objects.create_product('Laptop', 200.00, 10, self.category.id, 3000.00, 'Nothing')

        with self.assertRaises(ValidationError):
            product.full_clean()