from django.db import models

class Category(models.Model):
    name = models.CharField(max_length=100, verbose_name="نام دسته‌بندی")
    description = models.TextField(blank=True, verbose_name="توضیحات")

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "دسته‌بندی"
        verbose_name_plural = "دسته‌بندی‌ها"

class Product(models.Model):
    code = models.CharField(max_length=20, unique=True, verbose_name="کد کالا")
    name = models.CharField(max_length=100, verbose_name="نام کالا")
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, verbose_name="دسته‌بندی")
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="قیمت واحد (تومان)")
    description = models.TextField(blank=True, verbose_name="توضیحات")

    def __str__(self):
        return f"{self.code} - {self.name}"

    class Meta:
        verbose_name = "کالا"
        verbose_name_plural = "کالاها"