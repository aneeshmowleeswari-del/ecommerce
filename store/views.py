from django.shortcuts import render, redirect,get_object_or_404
from django.http import HttpResponse
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Profile,Product,Order,Cart,CartItem
from .forms import ProfileForm,UserRegistrationForm,ProductForm,OrderForm
from django.contrib.auth import authenticate, login, logout
from django.contrib.admin.views.decorators import staff_member_required










#                                         HOME 
# def home(request):
#     return render(request,'base.html')
def home(request):
    return render(request,'home.html')
def about(request):
    return render(request,'about.html')
#                                       AUTHENTICATION
def register_user(request):
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Registration successful! Please log in.")
            return redirect('login')
        else:
            messages.error(request, "Registration failed. Please check the details.")
    else:
        form = UserRegistrationForm()
    return render(request, 'register.html', {'form': form})


def login_user(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            messages.success(request, f"Welcome, {username}!")
            return redirect('dashboard')
        else:
            messages.error(request, "Invalid username or password.")
    return render(request, 'login.html')


def logout_user(request):
    logout(request)
    messages.info(request, "You have been logged out.")
    return redirect('login')

#                                       LOGIN REQUIRED
@login_required(login_url='login')
def dashboard(request):
    return render(request, 'dashboard.html')



# #                                              PROFILE

@login_required(login_url='login')
def profile(request):
  
    profile, created = Profile.objects.get_or_create(user=request.user)

    if request.method == "POST":
        form = ProfileForm(request.POST, instance=profile)
        if form.is_valid():
            form.save()
            messages.success(request, "Profile updated successfully!")
            return redirect('profile')  
        else:
            return render(request, 'profile.html', {'form': form})
    else:
        form = ProfileForm(instance=profile)
        return render(request, 'profile.html', {'form': form})

# #                                                 CART PART




#                                  PRODUCT PART


def all_products(request):
    products = Product.objects.all()
    return render(request, 'all_products.html', {'products': products})

@staff_member_required(login_url='login')
def addproduct(request):
    if request.method == "POST":
        form=ProductForm(request.POST,request.FILES)
        if form.is_valid():
            form.save()
            return redirect('all_products')    
        else:
            return render(request,'addpro.html',{'form':form})
    else:
        form = ProductForm()
        return render(request,"addpro.html",{"form":form})


@staff_member_required(login_url='login')
def product_edit(request,pid):
    pro=Product.objects.get(id=pid)
    if request.method == "POST":
        form=ProductForm(request.POST,request.FILES,instance=pro)
        if form.is_valid():
            form.save()
            return redirect('all_products')
    else:
        form=ProductForm(instance=pro)
    return render(request,'product_edit.html',{"pro":pro,'form':form})


@staff_member_required(login_url='login')
def product_delete(request,pid):
    pro=Product.objects.get(id=pid)
    if request.method == 'POST':
      pro.delete()
      return redirect('all_products')
    return render(request,'product_delete.html',{'product':pro})






#                                            ORDER PART
@login_required(login_url='login')
def add_order(request):
    if request.method == "POST":
        form = OrderForm(request.POST)
        if form.is_valid():
            order = form.save(commit=False)
            order.user = request.user
            order.save()
            return redirect('all_orders')
        else:
            return render(request, 'add_order.html', {'form': form})
    else:
        form = OrderForm()
        return render(request, 'add_order.html', {'form': form})



@login_required(login_url='login')
def all_orders(request):
    orders = Order.objects.filter(user=request.user)
    return render(request, 'all_orders.html', {'orders': orders})



@login_required(login_url='login')
def order_edit(request, oid):
    ord = Order.objects.filter(id=oid, user=request.user).first()   

    if ord:
        if request.method == "POST":
            form = OrderForm(request.POST, instance=ord)
            if form.is_valid():
                form.save()
                return redirect('all_orders')
        else:
            form = OrderForm(instance=ord)
        return render(request, 'order_edit.html', {"ord": ord, "form": form})
    else:
        return redirect('all_orders')   
    



@login_required(login_url='login')
def order_delete(request, oid):
    ord = Order.objects.filter(id=oid, user=request.user).first()   

    if ord:
        ord.delete()
    return redirect('all_orders')

#                    MODELS CART   and CART ITEMS functions
@login_required(login_url='login')
def cart_view(request):
    cart, _ = Cart.objects.get_or_create(user=request.user)
    items = cart.cartitem_set.all()
    total = sum(item.product.price * item.quantity for item in items)
    return render(request, 'cart_view.html', {'items': items, 'total': total})

@login_required(login_url='login')
def cart_add(request, pid):
    product = get_object_or_404(Product, id=pid)
    cart, _ = Cart.objects.get_or_create(user=request.user)
    if request.method == "POST":
        qty = int(request.POST.get('quantity', 1))
        item, created = CartItem.objects.get_or_create(cart=cart, product=product)
        item.quantity = item.quantity + qty if not created else qty
        item.save()
        return redirect('cart_view')
    return render(request, 'cart_add.html', {'product': product})





@login_required(login_url='login')
def cart_update(request, pid):
    item = get_object_or_404(CartItem, id=pid, cart__user=request.user)
    if request.method == "POST":
        qty = int(request.POST.get('quantity', 1))
        if qty <= 0:
            item.delete()
        else:
            item.quantity = qty
            item.save()
        return redirect('cart_view')
    return render(request, 'cart_update.html', {'item': item})


@login_required(login_url='login')
def cart_delete(request, pid):
    item = get_object_or_404(CartItem, id=pid, cart__user=request.user)
    if request.method == "POST":
        item.delete()
        return redirect('cart_view')
    return render(request, 'cart_delete.html', {'item': item})





# @login_required(login_url='login')
# def cart(request):
#     return render(request, 'cart.html')

# def add_to_cart(request, product_id):
#     products = Product.objects.filter(id=product_id)
#     if products:     
#         pro = products.first()
#         cart = request.session.get('cart', {})

#         if str(product_id) in cart:
#             cart[str(product_id)]['quantity'] += 1
#         else:
#             cart[str(product_id)] = {
#                 'name': pro.name,
#                 'price': pro.price,
#                 'quantity': 1
#             }

#         request.session['cart'] = cart
#         messages.success(request, f"{pro.name} added to cart!")
#     else:
#         messages.error(request, "Product not found!")

#     return redirect('cart_view')


# def cart_view(request):
#     cart = request.session.get('cart', {})
#     total = 0
#     for item in cart.values():
#         total += item['price'] * item['quantity']
#     return render(request, 'cart.html', {'cart': cart, 'total': total})


# def remove_from_cart(request, product_id):
#     cart = request.session.get('cart', {})
#     if str(product_id) in cart:
#         del cart[str(product_id)]
#         request.session['cart'] = cart
#         messages.success(request, "Item removed from cart!")
#     else:
#         messages.warning(request, "Item not found in cart.")
#     return redirect('cart_view')