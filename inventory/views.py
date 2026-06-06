from django.shortcuts import render,redirect,get_object_or_404
from . models import Inventory

# Create your views here.
def add_item(request):
    item_name=request.POST['item_name']
    item_quantity=request.POST['quantity']
    item_price=request.POST['price']
    item_category=request.POST['category']
    Inventory.objects.create(product_name=item_name,quantity=item_quantity,price=item_price,product_category=item_category)
    return redirect('home')





def edit_item(request,pk):
    get_item=get_object_or_404(Inventory,pk=pk)
    if request.method=='POST':
        item_name=request.POST['name']
        item_quantity=request.POST['quantity']
        item_price=request.POST['price']
        item_category=request.POST['category']
        

        get_item.product_name=item_name
        get_item.quantity=item_quantity
        get_item.price=item_price
        get_item.product_category=item_category
        get_item.save()
        return redirect('home')



    else:
        context={
            'get_item':get_item,
        }
        return render(request,'edit_item.html',context)

def delete_item(request,pk):
    get_item=get_object_or_404(Inventory,pk=pk)
    get_item.delete()
    return redirect('home')

    
