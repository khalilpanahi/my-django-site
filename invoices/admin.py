from django.contrib import admin
from .models import Invoice, InvoiceItem

@admin.register(Invoice)
class InvoiceAdmin(admin.ModelAdmin):
    list_display = ('invoice_number', 'customer', 'date_issued', 'get_total', 'payment_status')
    list_filter = ('payment_status', 'date_issued')
    search_fields = ('invoice_number', 'customer__name')
    readonly_fields = ('invoice_number',)

    def get_total(self, obj):
        return f"{obj.get_total():,} تومان"
    get_total.short_description = "جمع کل"

@admin.register(InvoiceItem)
class InvoiceItemAdmin(admin.ModelAdmin):
    list_display = ('invoice', 'product', 'quantity', 'unit_price', 'get_total')
    list_filter = ('invoice__date_issued',)

    def get_total(self, obj):
        return f"{obj.get_total():,} تومان"
    get_total.short_description = "جمع"