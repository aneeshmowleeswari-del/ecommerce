from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.hashers import make_password
from .models import Product,Order,Profile


class UserRegistrationForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput)
    confirm_password = forms.CharField(widget=forms.PasswordInput)

    class Meta:
        model = User
        fields = ['username', 'email', 'password']

    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get("password")
        confirm_password = cleaned_data.get("confirm_password")

        if password != confirm_password:
            raise forms.ValidationError("Passwords do not match.")
        cleaned_data["password"] = make_password(password)
        return cleaned_data


class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ['name', 'price', 'des', 'image', 'rate', 'count']


class OrderForm(forms.ModelForm):
    class Meta:
        model= Order 
        fields=['order_date']




class ProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ['fullname', 'address', 'phone_number1', 'phone_number2']
