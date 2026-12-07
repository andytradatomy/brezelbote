from django.db import models


class Bake(models.Model):
    name = models.CharField(max_length=80, unique=True)
    price_cents = models.PositiveIntegerField()
    left = models.PositiveIntegerField(default=0)

    def as_dict(self):
        return {"name": self.name, "price_cents": self.price_cents, "left": self.left}


class Preorder(models.Model):
    customer = models.CharField(max_length=80)
    bake = models.ForeignKey(Bake, on_delete=models.PROTECT)
    quantity = models.PositiveIntegerField()
    created = models.DateTimeField(auto_now_add=True)
