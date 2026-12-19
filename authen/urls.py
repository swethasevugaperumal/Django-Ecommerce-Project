from django.urls import path
from .views import *

urlpatterns = [
    path('register/', register, name='register'),
    path('login_/', login_, name='login_'),
    path('logout_/', logout_, name='logout_'),
    path('profile/', profile, name='profile'),
    path('forgot_pasw/', forgot_pasw, name='forgot_pasw'),
    path('reset_pasw/', reset_pasw, name='reset_pasw'),
    path('update_profile/', update_profile, name='update_profile'),

]