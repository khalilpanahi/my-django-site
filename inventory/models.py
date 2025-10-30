from django.db import models
from products.models import Product
from django.utils import timezone

class InventoryTransaction(models.Model):
    TRANSACTION_TYPES = (
        ('IN', 'ورود به انبار'),
        ('OUT', 'خروج از انبار'),
    )
    
    product = models.ForeignKey(Product, on_delete=models.CASCADE, verbose_name="کالا")
    transaction_type = models.CharField(max_length=3, choices=TRANSACTION_TYPES, verbose_name="نوع تراکنش")
    quantity = models.PositiveIntegerField(verbose_name="تعداد")
    date = models.DateTimeField(default=timezone.now, verbose_name="تاریخ")
    notes = models.TextField(blank=True, verbose_name="یادداشت")

    def __str__(self):
        return f"{self.product.name} - {self.get_transaction_type_display()} - {self.quantity}"

    class Meta:
        verbose_name = "تراکنش انبار"
        verbose_name_plural = "تراکنش‌های انبار"

class Inventory(models.Model):
    product = models.OneToOneField(Product, on_delete=models.CASCADE, verbose_name="کالا")
    quantity = models.PositiveIntegerField(default=0, verbose_name="موجودی")

    def __str__(self):
        return f"{self.product.name}: {self.quantity}"

    class Meta:
        verbose_name = "موجودی"
        verbose_name_plural = "موجودی‌ها"