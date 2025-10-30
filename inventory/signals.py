from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Inventory, InventoryTransaction

@receiver(post_save, sender=InventoryTransaction)
def update_inventory(sender, instance, created, **kwargs):
    if created:  # فقط وقتی تراکنش جدید ایجاد می‌شود
        inventory, _ = Inventory.objects.get_or_create(product=instance.product)
        if instance.transaction_type == 'IN':
            inventory.quantity += instance.quantity
        elif instance.transaction_type == 'OUT':
            inventory.quantity -= instance.quantity
        inventory.save()