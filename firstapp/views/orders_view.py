from rest_framework.decorators import api_view
from rest_framework.response import Response

from ..models import Order
from ..serializers.order_serializer import OrderSerializer


@api_view(["GET"])
def get_orders(request):
    orders = (
        Order.objects
        .prefetch_related(
            "payments",
            "order_items__item",
            "order_items__item_size"
        )
        .all()
    )

    serializer = OrderSerializer(orders, many=True)

    return Response(serializer.data)