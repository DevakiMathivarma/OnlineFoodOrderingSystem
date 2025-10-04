import os
from django.core.management.base import BaseCommand
from django.core.files import File
from django.conf import settings
from restaurants.models import MenuItem

class Command(BaseCommand):
    help = "Update MenuItem images to use fixed menu images"

    def handle(self, *args, **kwargs):
        # Path to menu images
        media_path = os.path.join(settings.MEDIA_ROOT, "menu_items")
        image_files = [
            "butterchicken.jpg",
            "cheeseburger.jpg",
            "dragonroll.jpg",
            "pizza.jpg",
            "pasta.jpg",
        ]

        # Check that all images exist
        missing = [f for f in image_files if not os.path.exists(os.path.join(media_path, f))]
        if missing:
            self.stdout.write(self.style.ERROR(f"Missing image files: {missing}"))
            return

        menu_items = MenuItem.objects.all()
        if not menu_items:
            self.stdout.write(self.style.WARNING("No MenuItem objects found."))
            return

        for i, menu in enumerate(menu_items):
            img_file = image_files[i % len(image_files)]
            img_full_path = os.path.join(media_path, img_file)
            with open(img_full_path, "rb") as f:
                # Overwrite image
                menu.image.save(img_file, File(f), save=True)

        self.stdout.write(self.style.SUCCESS(f"✅ Updated {menu_items.count()} MenuItem images successfully."))
