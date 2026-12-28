import json

from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt

from .models import Bake, Preorder

MAX_PREORDER = 24


def bakes(request):
    return JsonResponse({"bakes": [b.as_dict() for b in Bake.objects.order_by("name")]})


@csrf_exempt
def preorders(request):
    if request.method != "POST":
        return JsonResponse({"error": "use POST"}, status=405)
    try:
        data = json.loads(request.body)
        bake = Bake.objects.get(name=data["bake"])
        quantity = int(data["quantity"])
        customer = str(data["customer"]).strip()
    except (ValueError, KeyError, Bake.DoesNotExist):
        return JsonResponse({"error": "need customer, a known bake and a quantity"}, status=400)
    if not customer:
        return JsonResponse({"error": "customer is required"}, status=400)
    if not 1 <= quantity <= MAX_PREORDER:
        return JsonResponse({"error": f"quantity must be 1 to {MAX_PREORDER}"}, status=400)
    order = Preorder.objects.create(customer=customer, bake=bake, quantity=quantity)
    return JsonResponse({"id": order.id, "bake": bake.name, "quantity": quantity}, status=201)
