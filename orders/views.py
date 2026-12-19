
from django.shortcuts import render, redirect,get_object_or_404
from .forms import AddressForm
from django.contrib import messages
from authen.views import cart_count,pro_img 
from .models import AddressModel,OrderModel,OrderItemModel
from cart.models import CartModel


# Create your views here.
def add_address(request):

    prof_img = pro_img(request)
    cart_item = cart_count(request)

    if request.method == 'POST':
        form = AddressForm(request.POST)
        if form.is_valid():
            form_data = form.save(commit=False)
            form_data.user = request.user
            if form_data.is_default:
                if AddressModel.objects.filter(user=request.user, is_default=True).exists():
                    messages.error(request, 'You already have a default address..!')
                else:
                    form_data.save()
                    messages.success(request, 'Address added successfully..!')
                    return redirect('address_page')
            else:
                form_data.save()
                messages.success(request, 'Address added successfully..!')
                return redirect('address_page')
    else:
        form = AddressForm()
    return render(request, 'add_address.html', {
        'form': form,
        'cart_item': cart_item,
        'prof_img': prof_img
    })



def address_page(request):
    cart_item=cart_count(request)
    user_address=AddressModel.objects.filter(user=request.user)
    return render(request, 'address_page.html',{'cart_item':cart_item,'user_address':user_address})


def remove_address(request,pk):
       get_object_or_404(AddressModel,id=pk).delete()
       messages.success(request,'address removed successfully')
       return redirect('address_page')

def update_address(request,pk):
    user_address=get_object_or_404(AddressModel,id=pk)
    if request.method=='POST':
            form=AddressForm(request.POST,instance=user_address)
            if form.is_valid():
                form.save()
                messages.success(request,'address updated')
                return redirect('address_page')
    else:
            form=AddressForm(instance=user_address)
    return render(request,'update_address.html',{'form':form})


def check_out(request):
    if CartModel.objects.filter(user=request.user).count()>=1:          
        address_list=AddressModel.objects.filter(user=request.user)
        cart_value=CartModel.objects.filter(user=request.user)
        total_amount=sum(i.total_price for i in cart_value)
        return render(request,'check_out.html',{'address_list':address_list,'cart_value': cart_value,'total_amount': total_amount})
    else:
        messages.error(request,'there is no product')
        return redirect('cart_page')

def place_order(request):
    if request.method=='POST':
        selected_add=request.POST.get('selected_add')
        if selected_add:
            user_address=get_object_or_404(AddressModel,id=selected_add)
        else:
            try:
                user_address=AddressModel.objects.get(user=request.user,is_default=True)
            except:
                messages.error(request,'create a address')
                return redirect('check_out')
        cart_value=CartModel.objects.filter(user=request.user)
        total_amount=sum(i.total_price for i in cart_value)


        items=OrderModel.objects.create(
            user=request.user,
            address=user_address,
            total_amount=total_amount
        )
        for i in cart_value:
            OrderItemModel.objects.create(
                order=items,
                product=i.product,
                price=i.total_price,
                quantity=i.cquantity,
            )
            if i.product.quantity>=1:
                i.product.quantity-=i.cquantity
                i.product.save()
            else:
                i.product.is_available=False
                i.product.save()
        cart_value.delete()
        messages.success(request,'order placed successfully')
        return redirect('order_success',items.id)
    return redirect('order_success',items.id)



def order_success(request,pk):
    order = OrderModel.objects.get(id=pk)
    return render(request,'order_success.html',{'order':order})



def order_details(request,pk):
    cart_item = cart_count(request)
    prof_img = pro_img(request)
    order_det = OrderItemModel.objects.filter(order=pk)
    return render(request,'order_details.html',{'order_det':order_det , 'cart_item':cart_item, 'prof_img':prof_img})


def orders_page(request):
    cart_item = cart_count(request)
    prof_img = pro_img(request)
    all_orders = OrderModel.objects.filter(user = request.user)
    return render(request,'orders_page.html',{'all_orders':all_orders, 'cart_item':cart_item, 'prof_img':prof_img})

