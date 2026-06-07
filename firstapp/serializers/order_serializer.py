from rest_framework import serializers
from ..models import Order, OrderItem, Item, ItemSize, Payment


class ItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = Item
        fields = [
            'id',
            'name',
        ]


class ItemSizeSerializer(serializers.ModelSerializer):
    class Meta:
        model = ItemSize
        fields = [
            'id',
            'size',
            'price',
        ]


class OrderItemSerializer(serializers.ModelSerializer):
    item = ItemSerializer(read_only=True)
    item_size = ItemSizeSerializer(read_only=True)

    class Meta:
        model = OrderItem
        fields = [
            'id',
            'item',
            'item_size',
            'quantity',
            'price',
            'total_price',
        ]


class PaymentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Payment
        fields = [
            'id',
            'payment_id',
            'payment_date',
            'amount_due',
            'tips',
            'discount',
            'total_paid',
            'payment_type',
            'payment_status',
        ]


class OrderSerializer(serializers.ModelSerializer):
    order_items = OrderItemSerializer(
        many=True,
        read_only=True
    )

    payments = PaymentSerializer(
        many=True,
        read_only=True
    )

    class Meta:
        model = Order
        fields = [
            'id',
            'order_id',
            'total_price',
            'status',
            'order_items',
            'payments',
            'created_at',
            'updated_at',
        ]