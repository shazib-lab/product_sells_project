
from django.contrib import admin
from django.urls import path,include
from my_app.views import *

urlpatterns = [
    path('', registerPage, name="register"),
    path('login/', loginPage, name="login"),
    path('logputPage/', logoutPage, name="logout"),
    path('home/', homePage, name="home"),
    
    #-------profile-------
    path('profilePage/', profilePage, name="profile"),
    
    #----product-----
    path('productlistpage/', productlistpage, name="productlist"),
    path('addproductpage/', addproductpage, name="addproductpage"),
    
    path('editepage/<int:id>/', editepage, name="edite"),
    path('deletepage/<int:id>/', deletepage, name="delete"),
    
    
    #----studnet----------
    path('studentlist/', studentlist, name="studentlist"),
    path('studentadd/', studentadd, name="studentadd"),
    path('editPage/<int:id>/', editPage, name="edite"),
] 
