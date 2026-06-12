from django.core.management.base import BaseCommand
from signals_demo.rectangle import Rectangle


class Command(BaseCommand):
    help = "Demonstrates iteration over the custom Rectangle class."

    def handle(self, *args, **options):
        import sys
        try:
            sys.stdout.reconfigure(encoding='utf-8')
        except AttributeError:
            pass
        
        print("========================================")
        print("  Rectangle Class — Iteration Demo")
        print("========================================")
        
        rect = Rectangle(length=10, width=5)
        print(f"Created: Rectangle(length={rect.length}, width={rect.width})")
        print("Iterating:")
        for item in rect:
            print(f"  {item}")
