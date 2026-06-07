from decimal import Decimal

from django.core.management.base import BaseCommand

from firstapp.models import (
    Menu,
    Category,
    Item,
    ItemSize,
    Order,
    OrderItem,
    Payment,
)


class Command(BaseCommand):
    help = "Seed sample restaurant data"

    def handle(self, *args, **kwargs):
        Payment.objects.all().delete()
        OrderItem.objects.all().delete()
        Order.objects.all().delete()
        ItemSize.objects.all().delete()
        Item.objects.all().delete()
        Category.objects.all().delete()
        Menu.objects.all().delete()

        # MENUS

        food = Menu.objects.create(name="Food")
        drinks = Menu.objects.create(name="Drinks")

        # CATEGORIES

        starters = Category.objects.create(
            menu=food,
            name="Starters"
        )

        soft_drinks = Category.objects.create(
            menu=drinks,
            name="Soft Drinks"
        )

        mains = Category.objects.create(
            menu=food,
            name="Mains"
        )

        desserts = Category.objects.create(
            menu=drinks,
            name="Desserts"
        )

        hot_drinks = Category.objects.create(
            menu=drinks,
            name="Hot Drinks"
        )

        # ITEMS

        item1 = Item.objects.create(
            menu=food,
            category=starters,
            name="Item1"
        )

        item2 = Item.objects.create(
            menu=food,
            category=starters,
            name="Item2"
        )

        item3 = Item.objects.create(
            menu=drinks,
            category=soft_drinks,
            name="Item3"
        )

        item4 = Item.objects.create(
            menu=drinks,
            category=soft_drinks,
            name="Item4"
        )

        item5 = Item.objects.create(
            menu=food,
            category=soft_drinks,
            name="Item5"
        )

        item6 = Item.objects.create(
            menu=food,
            category=mains,
            name="Item6"
        )

        item7 = Item.objects.create(
            menu=food,
            category=mains,
            name="Item7"
        )

        item8 = Item.objects.create(
            menu=drinks,
            category=desserts,
            name="Item8"
        )

        item9 = Item.objects.create(
            menu=drinks,
            category=desserts,
            name="Item9"
        )

        item10 = Item.objects.create(
            menu=drinks,
            category=hot_drinks,
            name="Item10"
        )

        # ITEM SIZES

        ItemSize.objects.create(
            item=item1,
            size="Small",
            price=1.50
        )

        ItemSize.objects.create(
            item=item1,
            size="Large",
            price=2.50
        )

        ItemSize.objects.create(
            item=item2,
            size=None,
            price=3.00
        )

        ItemSize.objects.create(
            item=item3,
            size=None,
            price=2.50
        )

        ItemSize.objects.create(
            item=item4,
            size=None,
            price=1.50
        )

        ItemSize.objects.create(
            item=item5,
            size=None,
            price=1.00
        )

        ItemSize.objects.create(
            item=item6,
            size="Small",
            price=2.50
        )

        ItemSize.objects.create(
            item=item6,
            size="Large",
            price=3.60
        )

        ItemSize.objects.create(
            item=item7,
            size=None,
            price=2.50
        )

        ItemSize.objects.create(
            item=item8,
            size="Small",
            price=3.75
        )

        ItemSize.objects.create(
            item=item8,
            size="Large",
            price=6.50
        )

        ItemSize.objects.create(
            item=item9,
            size=None,
            price=1.50
        )

        ItemSize.objects.create(
            item=item10,
            size=None,
            price=2.00
        )

        # ORDERS

        sizes = ItemSize.objects.select_related("item")

        for index, item_size in enumerate(sizes, start=1):
            quantity = 2

            price = Decimal(str(item_size.price))
            total_price = price * quantity

            order = Order.objects.create(
                order_id=f"ORD{index:04d}",
                total_price=total_price,
                status="Completed",
            )

            OrderItem.objects.create(
                order=order,
                item=item_size.item,
                item_size=item_size,
                quantity=quantity,
                price=price,
                total_price=total_price,
            )

            Payment.objects.create(
                order=order,
                payment_date="01 Oct 2025",
                payment_id=f"PAY{index:04d}",
                amount_due=float(total_price),
                tips=0,
                discount=0,
                total_paid=float(total_price),
                payment_type="Card",
                payment_status="Completed",
            )

        self.stdout.write(
            self.style.SUCCESS(
                "Database seeded successfully."
            )
        )