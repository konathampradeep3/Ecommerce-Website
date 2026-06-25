from django.urls import path,re_path
from app.views import *
app_name='app'
from django.contrib.auth.decorators import login_required

urlpatterns = [path('',login_user,name='login_user'),
               path('signup/',Signup,name='signup'),
               path('forgotpassword/',forgotpassword,name='forgotpassword'),
               path('index/',IndexList.as_view(),name='index'),
               path('logout_user/',logout_user,name='logout_user'),
               path('profile/',Profile_display,name='profile'),
               path('change/',changepassword,name='change'),
               path('index/<str:pk>/',Detail_View.as_view(),name='Detail_view'),
               re_path('(?P<pk>\d+)/',Detail2_View.as_view(),name='Detail2_view'),
               path('buynow/',buynow,name='Buynow'),
               path('cartlist/',cart_list.as_view(),name='cartlist'),
               path('search/',search,name='search'),
                  
]

