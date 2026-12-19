
from django.shortcuts import render,redirect,get_object_or_404
from django.contrib import messages
from .forms import RegisterForm
from .models import ProfileImage
from django.contrib.auth.models import User
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth import login,logout,authenticate
from cart.models import CartModel
# Create your views here.
 
def pro_img(request):
    prof_img = ProfileImage.objects.get_or_create(user=request.user)
    return prof_img[0]

def cart_count(request):
    return CartModel.objects.filter(user=request.user).count()

# register
def register(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user_obj=form.save()
            ProfileImage.objects.create(user=user_obj)
            messages.success(request, 'Registration successful. You can now log in.')
            return redirect('login_')
    else:
        form=RegisterForm()
    return render(request,'register.html',{'form':form})


# login
def login_(request):
    if request.method == 'POST':
        form = AuthenticationForm(request,request.POST)
        if form.is_valid():
            user_obj=form.get_user()
            login(request,user_obj)
            messages.success(request, 'Login successful.')
            return redirect('home')
    else:
         form=AuthenticationForm()  
    return render(request,'login_.html', {'form': form})

# logout
def logout_(request):
    logout(request)
    messages.success(request,'successefully logout')
    return redirect('login_')

def profile(request):
    prof_img=pro_img(request)
    cart_item=cart_count(request)
    return render(request,'profile.html',{'prof_img':prof_img,'cart_item':cart_item})


def forgot_pasw(request):
    if request.method=='POST':
        if 'uname' in request.POST:
            uname=request.POST['uname']
            try:
                global user
                user=User.objects.get(username=uname)
                return render(request,'forgot_pasw.html',{'new':True,'u':user})
            except:
                messages.error(request,'username does not exist..!')
                return redirect('forgot_pasw')
 
        if 'new_pasw' in request.POST:
            new_pasw=request.POST['new_pasw']
            conf_pasw=request.POST['conf_pasw']

        if new_pasw != conf_pasw :
            messages.error(request,'new password and confirm password is not matching')
            return redirect('forgot _pasw')

        if user.check_password(new_pasw):
            messages.error(request,'new password is matching with old password..')
            return redirect('forgot_pasw')

        user.set_password(new_pasw)
        user.save()
        messages.success(request,'Password Changed Sccessfully....')
    return render(request,'forgot_pasw.html')


# resetpasw
def reset_pasw(request):
    cart_item=cart_count(request)
    if request.method == 'POST':

        if 'old_pasw' in request.POST:

            old_pasw = request.POST['old_pasw']

            user = authenticate(
                username=request.user.username,
                password=old_pasw
            )

            if user:
                return render(request, 'reset_pasw.html', {'new': True})

            else:
                messages.error(request, 'Entered password is wrong')
                return redirect('reset_pasw')

        if 'new_pasw' in request.POST:

            new_pasw = request.POST['new_pasw']
            com_pasw = request.POST['com_pasw']

            if new_pasw != com_pasw:
                messages.error(request, 'Passwords are not matching')
                return render(request, 'reset_pasw.html', {'new': True})

            user_obj = request.user

            if user_obj.check_password(new_pasw):
                messages.error(request, 'New password is same as old password')
                return render(request, 'reset_pasw.html', {'new': True})

            user_obj.set_password(new_pasw)
            user_obj.save()

            messages.success(request, 'Password changed successfully')
            return redirect('login_')

    return render(request, 'reset_pasw.html',{'cart_item':cart_item})

from django.contrib.auth.models import User

def update_profile(request):
    user_obj = get_object_or_404(User, username=request.user)
    pro = get_object_or_404(ProfileImage, user=request.user)

    prof_img = pro_img(request)
    cart_item = cart_count(request)

    if request.method == 'POST':
        fname = request.POST['fname']
        lname = request.POST['lname']
        email = request.POST['email']
        pic = request.FILES.get('pic')

        user_obj.first_name = fname
        user_obj.last_name = lname
        user_obj.email = email

        if pic:
            pro.pic = pic

        pro.save()
        user_obj.save()

        messages.success(request, 'Profile updated successfully')
        return redirect('profile')

    return render(request, 'update_profile.html', {
        'prof_img': prof_img,
        'cart_item': cart_item
    })