from django.db import models

# Create your models here.
class Inventory(models.Model):
    CATEGORY_LIST = [
            ('electronics', 'Electronics'),
            ('apparel', 'Apparel & Clothing'),
            ('office', 'Office Supplies'),
            ('home', 'Home & Kitchen'),
            ('other', 'Other'),
        ]
    product_name=models.CharField(max_length=200)
    quantity=models.IntegerField()
    price=models.DecimalField(max_digits=10,decimal_places=2)
    product_category=models.CharField(max_length=50,choices=CATEGORY_LIST, default='other')
    created_at=models.DateTimeField(auto_now_add=True)
    modified_at=models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.product_name

