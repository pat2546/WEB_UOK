from django.db import models

class ContactInquiry(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100, blank=True, null=True)
    line_id = models.CharField(max_length=100, blank=True, null=True)
    mobile_phone = models.CharField(max_length=20)
    message = models.TextField(blank=True, null=True)
    submitted_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'contact_inquiries'  # กำหนดให้ชื่อตารางตรงกับใน MySQL

from django.db import models

class Product(models.Model):
    name = models.CharField(max_length=255)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    unit_price_info = models.CharField(max_length=100, blank=True, null=True)
    badge_text = models.CharField(max_length=50, blank=True, null=True)
    image_name = models.CharField(max_length=255)

    class Meta:
        db_table = 'products'