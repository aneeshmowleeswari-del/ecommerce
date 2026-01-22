from django.urls import path
from . import views

urlpatterns = [

    #                       HOME 
    path('', views.home, name='home'),
    path('about',views.about,name='about'),

    #              AUTHENTICATION 
    path('register/', views.register_user, name='register'),
    path('login/', views.login_user, name='login'),
    path('logout/', views.logout_user, name='logout'),

    #                   DASHBOARD 
    path('dashboard/', views.dashboard, name='dashboard'),

    #                         PROFILE 
    path('profile/', views.profile, name='profile'),

    #                       CART 
    # path('cart/', views.cart, name='cart'),
    # path('cart_view/', views.cart_view, name='cart_view'),
    # path('add_to_cart/<int:product_id>/', views.add_to_cart, name='add_to_cart'),
    # path('remove_from_cart/<int:product_id>/', views.remove_from_cart, name='remove_from_cart'),

    #                           PRODUCT 
    path('all_products/', views.all_products, name='all_products'),
    path('addproduct/', views.addproduct, name='addproduct'),
    path('product_edit/<int:pid>/', views.product_edit, name='product_edit'),
    path('product_delete/<int:pid>/', views.product_delete, name='product_delete'),

    #                                ORDER 
    path('add_order/', views.add_order, name='add_order'),
    path('all_orders/', views.all_orders, name='all_orders'),
    path('order_edit/<int:oid>/', views.order_edit, name='order_edit'),
    path('order_delete/<int:oid>/', views.order_delete, name='order_delete'),



        # CART CRUD
    path('cart/view/',views.cart_view,name='cart_view'),
    path('cart/add/<int:pid>',views.cart_add,name='cart_add'),
    path('cart/update/<int:pid>',views.cart_update,name='cart_update'),
    path('cartdelete/<int:pid>',views.cart_delete,name='cart_delete'),




]
