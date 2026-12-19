
from django.shortcuts import render,redirect,get_object_or_404
from product.models import ProductsModel
from .models import CartModel
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from authen.views import cart_count

# Create your views here.

@login_required(login_url='login_')
def add_to_cart(request, pk):
    cart_prod = get_object_or_404(ProductsModel,id=pk)

    try:
        cart_value = CartModel.objects.get(product=cart_prod,user=request.user)
        if cart_prod.quantity>1:
            cart_value.cquantity += 1
            cart_value.total_price += cart_value.product.price
            cart_value.save()
            messages.success(request,'quantity of product is increased')
            return redirect('home')
        else:
            messages.error(request,'out of stock')
            return redirect('home')

    except:
        if cart_prod.quantity>=1:
            CartModel.objects.create(
                product=cart_prod,
                user=request.user,
                total_price=cart_prod.price
            )
        messages.success(request,'product is added to cart')

    return redirect('home')


@login_required(login_url='login_')
def cart_page(request):
    cart_products = CartModel.objects.filter(user=request.user)
    cart_item = cart_count(request)
    TA = 0

    for item in cart_products:
        TA += item.total_price

    return render(request,'cart_page.html',{
        'cart_products':cart_products,
        'TA':TA,
        'cart_item':cart_item
    })


@login_required(login_url='login_')
def remove_cart(request,pk):
    get_object_or_404(CartModel,id=pk,user=request.user).delete()
    messages.success(request,'item removed successfully..!')
    return redirect('cart_page')


@login_required(login_url='login_')
def plus(request,pk):
    cart_prod = get_object_or_404(CartModel,id=pk,user=request.user)

    if cart_prod.cquantity < cart_prod.product.quantity:

        cart_prod.cquantity += 1
        cart_prod.total_price += cart_prod.product.price
        cart_prod.save()
        messages.success(request,'cart product quantity increased')
    else:
        messages.error(request,'no more stock available')
    return redirect('cart_page')


@login_required(login_url='login_')
def minus(request,pk):
    cart_prod = get_object_or_404(CartModel,id=pk,user=request.user)

    if cart_prod.cquantity > 1:
        cart_prod.cquantity -= 1
        cart_prod.total_price -= cart_prod.product.price
        cart_prod.save()
        messages.success(request,'cart product quantity decreased')
        return redirect('cart_page')

    else:
        cart_prod.delete()
        messages.success(request,'cart product removed')
        return redirect('cart_page')
