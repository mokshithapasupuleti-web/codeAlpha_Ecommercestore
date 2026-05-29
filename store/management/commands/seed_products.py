from django.core.management.base import BaseCommand
from store.models import Product

class Command(BaseCommand):
    help = 'Add sample products'

    def handle(self, *args, **kwargs):
        products = [
            {'name': 'Smart Watch', 'description': 'A stylish smartwatch with health tracking, notifications, and 7-day battery life. Compatible with Android and iOS.', 'price': 999, 'stock': 20},
            {'name': 'Headphones', 'description': 'Premium over-ear headphones with active noise cancellation, 30-hour battery, and Hi-Fi sound quality.', 'price': 1499, 'stock': 15},
            {'name': 'Mobile Phone', 'description': 'Budget smartphone with 6.5" display, 5000mAh battery, 48MP camera, and 4GB RAM.', 'price': 12999, 'stock': 10},
            {'name': 'Laptop Stand', 'description': 'Adjustable aluminum laptop stand compatible with all 13-17 inch laptops. Ergonomic design for better posture.', 'price': 799, 'stock': 25},
            {'name': 'Wireless Mouse', 'description': 'Compact wireless mouse with 1600 DPI, silent clicks, and 12-month battery life. Works on any surface.', 'price': 449, 'stock': 30},
            {'name': 'USB-C Hub', 'description': '7-in-1 USB-C hub with HDMI, 3x USB 3.0, SD card reader, and 100W PD charging pass-through.', 'price': 1299, 'stock': 18},
        ]
        for p in products:
            Product.objects.get_or_create(name=p['name'], defaults=p)
        self.stdout.write(self.style.SUCCESS(f'Added {len(products)} sample products!'))
