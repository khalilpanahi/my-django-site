from django.db import models
from django.utils import timezone
from customers.models import Customer
from products.models import Product
from inventory.models import Inventory, InventoryTransaction
from django.db.models import Max

class Invoice(models.Model):
    PAYMENT_STATUS = (
        ('PENDING', 'در انتظار پرداخت'),
        ('PAID', 'پرداخت شده'),
        ('CANCELLED', 'لغو شده'),
    )

    customer = models.ForeignKey(Customer, on_delete=models.CASCADE, verbose_name="مشتری")
    invoice_number = models.CharField(max_length=20, unique=True, verbose_name="شماره فاکتور")
    date_issued = models.DateTimeField(default=timezone.now, verbose_name="تاریخ صدور")
    due_date = models.DateTimeField(verbose_name="تاریخ سررسید")
    discount = models.DecimalField(max_digits=10, decimal_places=2, default=0, verbose_name="تخفیف (تومان)")
    tax_rate = models.DecimalField(max_digits=5, decimal_places=2, default=9, verbose_name="درصد مالیات")  # مثلاً 9%
    payment_status = models.CharField(max_length=10, choices=PAYMENT_STATUS, default='PENDING', verbose_name="وضعیت پرداخت")
    notes = models.TextField(blank=True, verbose_name="یادداشت")

    def get_total_before_tax(self):
        return sum(item.get_total() for item in self.items.all())

    def get_tax_amount(self):
        return self.get_total_before_tax() * (self.tax_rate / 100)

    def get_total(self):
        total = self.get_total_before_tax() + self.get_tax_amount() - self.discount
        return max(total, 0)

    def __str__(self):
        return f"فاکتور {self.invoice_number} - {self.customer.name}"

    class Meta:
        verbose_name = "فاکتور"
        verbose_name_plural = "فاکتورها"


class InvoiceItem(models.Model):
    invoice = models.ForeignKey(Invoice, related_name='items', on_delete=models.CASCADE, verbose_name="فاکتور")
    product = models.ForeignKey(Product, on_delete=models.CASCADE, verbose_name="کالا")
    quantity = models.PositiveIntegerField(verbose_name="تعداد")
    unit_price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="قیمت واحد")

    def get_total(self):
        return self.quantity * self.unit_price

    def __str__(self):
        return f"{self.product.name} × {self.quantity}"

    class Meta:
        verbose_name = "آیتم فاکتور"
        verbose_name_plural = "آیتم‌های فاکتور"

    # کاهش موجودی هنگام ذخیره آیتم
    def save(self, *args, **kwargs):
        is_new = self.pk is None
        super().save(*args, **kwargs)
        if is_new:
            # کاهش موجودی
            inventory = Inventory.objects.get(product=self.product)
            if inventory.quantity < self.quantity:
                raise ValueError(f"موجودی کافی برای {self.product.name} وجود ندارد!")
            inventory.quantity -= self.quantity
            inventory.save()

            # ثبت تراکنش خروج
            InventoryTransaction.objects.create(
                product=self.product,
                transaction_type='OUT',
                quantity=self.quantity,
                notes=f"فاکتور {self.invoice.invoice_number}"
            )
    
    

def save(self, *args, **kwargs):
    if not self.invoice_number:
        # تولید شماره فاکتور: INV-YYYYMMDD-XXX
        today = timezone.now().strftime('%Y%m%d')
        last_invoice = Invoice.objects.filter(
            invoice_number__startswith=f'INV-{today}'
        ).aggregate(Max('invoice_number'))
        last_number = last_invoice['invoice_number__max']
        if last_number:
            seq = int(last_number[-3:]) + 1
        else:
            seq = 1
        self.invoice_number = f'INV-{today}-{seq:03d}'
    super().save(*args, **kwargs)