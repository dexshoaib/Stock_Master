from django.shortcuts import render
from django.db.models import Sum,F
from inventory.models import Inventory

def home(request):
    items = Inventory.objects.all()
    total_stock = Inventory.objects.aggregate(Sum('quantity'))['quantity__sum'] or 0
    total_value = items.aggregate(
        stock_value=Sum(F('price') * F('quantity'))
    )['stock_value'] or 0
    context={
        'items':items,
        'total_stock':total_stock,
        'total_value': total_value
    }

    return render(request,'home.html',context)