from django.db import models


class BaseModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True


class Menu(BaseModel):
    name = models.CharField(max_length=255)

    class Meta:
        db_table = "menus"

    def __str__(self):
        return self.name


class Category(BaseModel):
    menu = models.ForeignKey(
        Menu,
        on_delete=models.CASCADE,
        related_name="categories"
    )
    name = models.CharField(max_length=255)

    class Meta:
        db_table = "categories"
    
    def __str__(self):
        return self.name


class Item(BaseModel):
    menu = models.ForeignKey(
        Menu,
        on_delete=models.CASCADE,
        related_name="items"
    )
    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,
        related_name="items"
    )
    name = models.CharField(max_length=255)

    class Meta:
            db_table = "items"

    def __str__(self):
        return self.name


class ItemSize(BaseModel):
    item = models.ForeignKey(
        Item,
        on_delete=models.CASCADE,
        related_name="sizes"
    )

    size = models.CharField(
        max_length=100,
        null=True,
        blank=True
    )

    # Keeping FloatField as requested
    price = models.FloatField()

    class Meta:
        db_table = "item_sizes"

    def __str__(self):
        return f"{self.item.name} - {self.size or 'Default'}"


class Order(BaseModel):
    order_id = models.CharField(
        max_length=255,
        unique=True
    )

    total_price = models.DecimalField(
        max_digits=10,
        decimal_places=5
    )

    # Keeping CharField as requested
    status = models.CharField(max_length=255)

    class Meta:
        db_table = "orders"

    def __str__(self):
        return self.order_id


class OrderItem(BaseModel):
    order = models.ForeignKey(
        Order,
        on_delete=models.CASCADE,
        related_name="order_items"
    )

    item = models.ForeignKey(
        Item,
        on_delete=models.CASCADE,
        related_name="order_items"
    )

    item_size = models.ForeignKey(
        ItemSize,
        on_delete=models.CASCADE,
        related_name="order_items",
        null=True,
        blank=True
    )

    quantity = models.PositiveIntegerField()

    price = models.DecimalField(
        max_digits=10,
        decimal_places=5
    )

    total_price = models.DecimalField(
        max_digits=10,
        decimal_places=5
    )
    class Meta:
        db_table = "order_items"

    def __str__(self):
        return f"{self.order.order_id} - {self.item.name}"


class Payment(BaseModel):
    order = models.ForeignKey(
        Order,
        on_delete=models.CASCADE,
        related_name="payments"
    )

    # Keeping CharField as requested
    payment_date = models.CharField(max_length=255)

    payment_id = models.CharField(
        max_length=255,
        unique=True
    )

    # Keeping FloatFields as requested
    amount_due = models.FloatField()
    tips = models.FloatField(default=0)
    discount = models.FloatField(default=0)
    total_paid = models.FloatField()

    # Keeping CharFields as requested
    payment_type = models.CharField(max_length=255)
    payment_status = models.CharField(max_length=255)

    class Meta:
        db_table = "payments"
        
    def __str__(self):
        return self.payment_id