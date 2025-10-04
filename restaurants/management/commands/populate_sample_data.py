from django.core.management.base import BaseCommand
from restaurants.models import Restaurant, MenuItem
import random
import requests
from django.core.files.base import ContentFile

class Command(BaseCommand):
    help = 'Populate database with sample restaurants and menu items with matching images'

    def handle(self, *args, **kwargs):
        # Clear existing data
        Restaurant.objects.all().delete()
        MenuItem.objects.all().delete()

        # Sample restaurant names and images
        restaurant_data = [
            ("Pizza Palace", "https://images.unsplash.com/photo-1600891964599-f61ba0e24092?auto=format&fit=crop&w=600&q=80"),
            ("Sushi World", "https://images.unsplash.com/photo-1553621042-f6e147245754?auto=format&fit=crop&w=600&q=80"),
            ("Burger Hub", "https://images.unsplash.com/photo-1565299624946-b28f40a0ae38?auto=format&fit=crop&w=600&q=80"),
            ("Taco Town", "https://images.unsplash.com/photo-1627308595229-7830a5c91f9f?auto=format&fit=crop&w=600&q=80"),
            ("Pasta Corner", "https://images.unsplash.com/photo-1604908177523-53679d78b0ab?auto=format&fit=crop&w=600&q=80"),
            ("Curry House", "https://images.unsplash.com/photo-1617196037647-3180f6e66b20?auto=format&fit=crop&w=600&q=80"),
            ("Vegan Delight", "https://images.unsplash.com/photo-1604908177523-53679d78b0ab?auto=format&fit=crop&w=600&q=80"),
            ("BBQ Barn", "https://images.unsplash.com/photo-1553621042-f6e147245754?auto=format&fit=crop&w=600&q=80"),
            ("Seafood Shack", "https://images.unsplash.com/photo-1600891964599-f61ba0e24092?auto=format&fit=crop&w=600&q=80"),
            ("Dessert Heaven", "https://images.unsplash.com/photo-1606741963642-1c3c1e7c5b8d?auto=format&fit=crop&w=600&q=80"),
        ]

        # Sample menu items and matching images
        menu_samples = [
            ("Margherita Pizza", "Classic pizza with tomato and cheese", "https://images.unsplash.com/photo-1594007651667-ef5e3de7e1e4?auto=format&fit=crop&w=400&q=80"),
            ("Pepperoni Pizza", "Pepperoni and mozzarella cheese pizza", "https://images.unsplash.com/photo-1601924582970-8d216b1c3641?auto=format&fit=crop&w=400&q=80"),
            ("California Roll", "Crab, avocado, cucumber sushi roll", "https://images.unsplash.com/photo-1617196037655-5a92b80e66b2?auto=format&fit=crop&w=400&q=80"),
            ("Dragon Roll", "Eel and cucumber sushi roll topped with avocado", "https://images.unsplash.com/photo-1620588077981-5d1f0435a1ff?auto=format&fit=crop&w=400&q=80"),
            ("Cheeseburger", "Beef burger with cheddar cheese", "https://images.unsplash.com/photo-1601050690916-6fa2a5f9e52e?auto=format&fit=crop&w=400&q=80"),
            ("Bacon Burger", "Beef burger with crispy bacon", "https://images.unsplash.com/photo-1627308595229-7830a5c91f9f?auto=format&fit=crop&w=400&q=80"),
            ("Taco Al Pastor", "Taco with marinated pork", "https://images.unsplash.com/photo-1617196037502-b8e1b8df50fa?auto=format&fit=crop&w=400&q=80"),
            ("Veggie Pasta", "Pasta with mixed vegetables", "https://images.unsplash.com/photo-1604908177523-53679d78b0ab?auto=format&fit=crop&w=400&q=80"),
            ("Butter Chicken", "Creamy spiced chicken curry", "https://images.unsplash.com/photo-1617196037647-3180f6e66b20?auto=format&fit=crop&w=400&q=80"),
            ("Chocolate Cake", "Rich chocolate layered cake", "https://images.unsplash.com/photo-1606741963642-1c3c1e7c5b8d?auto=format&fit=crop&w=400&q=80"),
        ]

        for r_name, r_image_url in restaurant_data:
            # Create restaurant
            r = Restaurant.objects.create(
                name=r_name,
                address=f"{random.randint(10,999)} Example Street, City"
            )

            # Assign restaurant image
            try:
                response = requests.get(r_image_url)
                r.image.save(f"{r_name.replace(' ','')}.jpg", ContentFile(response.content), save=True)
            except Exception as e:
                print(f"Failed to download image for {r_name}: {e}")

            # Create 5-10 random menu items per restaurant
            items_count = random.randint(5, 10)
            for _ in range(items_count):
                menu_item_data = random.choice(menu_samples)
                name, desc, img_url = menu_item_data
                price = round(random.uniform(5.0, 25.0), 2)
                item = MenuItem.objects.create(
                    restaurant=r,
                    name=name,
                    description=desc,
                    price=price
                )
                # Assign menu item image
                try:
                    response = requests.get(img_url)
                    item.image.save(f"{name.replace(' ','')}.jpg", ContentFile(response.content), save=True)
                except Exception as e:
                    print(f"Failed to download image for {name}: {e}")

        self.stdout.write(self.style.SUCCESS("Sample restaurants and menu items with images created successfully!"))
