import json

from django.test import TestCase

from .models import Bake, Preorder


class BakeryApiTests(TestCase):
    def setUp(self):
        Bake.objects.create(name="Laugenbrezel", price_cents=120, left=30)
        Bake.objects.create(name="Butterbrezel", price_cents=180, left=12)

    def test_bakes_are_listed_by_name(self):
        names = [b["name"] for b in self.client.get("/api/bakes/").json()["bakes"]]
        self.assertEqual(names, ["Butterbrezel", "Laugenbrezel"])

    def post(self, **data):
        return self.client.post("/api/preorders/", json.dumps(data), content_type="application/json")

    def test_preorder_is_created(self):
        response = self.post(customer="Frau Huber", bake="Laugenbrezel", quantity=6)
        self.assertEqual(response.status_code, 201)
        self.assertEqual(response.json()["quantity"], 6)
        self.assertEqual(Preorder.objects.count(), 1)

    def test_preorder_rejects_blank_customer_names(self):
        response = self.post(customer="", bake="Laugenbrezel", quantity=6)
        self.assertEqual(response.status_code, 400)
        self.assertEqual(response.json(), {"error": "customer is required"})
        self.assertEqual(Preorder.objects.count(), 0)

    def test_preorder_rejects_whitespace_customer_names(self):
        response = self.post(customer="   ", bake="Laugenbrezel", quantity=6)
        self.assertEqual(response.status_code, 400)
        self.assertEqual(response.json(), {"error": "customer is required"})
        self.assertEqual(Preorder.objects.count(), 0)

    def test_preorder_rejects_unknown_bake_and_large_quantity(self):
        self.assertEqual(self.post(customer="A", bake="Croissant", quantity=1).status_code, 400)
        response = self.post(customer="A", bake="Laugenbrezel", quantity=25)
        self.assertEqual(response.status_code, 400)
        self.assertEqual(response.json(), {"error": "quantity must be 1 to 24"})
