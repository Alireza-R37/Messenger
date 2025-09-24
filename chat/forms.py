from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from .models import Room, Message


class RoomForm(forms.ModelForm):
    password = forms.CharField(label="پسورد گروه", widget=forms.PasswordInput)


    class Meta:
        model = Room
        fields = ["name", "password"]


    def save(self, commit=True):
        room = super().save(commit=False)
        # name ذخیره می‌شود، سپس پسورد ست می‌گردد
        room.set_password(self.cleaned_data["password"])
        if commit:
            room.save()
        return room


class RoomJoinForm(forms.Form):
    username = forms.CharField(label="نام گروه")
    password = forms.CharField(label="پسورد", widget=forms.PasswordInput)


class MessageForm(forms.ModelForm):
    class Meta:
        model = Message
        fields = ["content"]
        widgets = {"content": forms.Textarea(attrs={"rows": 2, "placeholder": "پیامت رو بنویس..."})}


class SignupForm(UserCreationForm):
    class Meta:
        model = User
        fields = ("username", "password1", "password2")