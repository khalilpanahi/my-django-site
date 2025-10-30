from django.db import models

class Customer(models.Model):
    name = models.CharField(max_length=100, verbose_name="نام مشتری")  # پشتیبانی از فارسی در admin
    phone = models.CharField(max_length=15, verbose_name="شماره تلفن")
    email = models.EmailField(blank=True, verbose_name="ایمیل")
    address = models.TextField(blank=True, verbose_name="آدرس")

    def __str__(self):
        return self.name