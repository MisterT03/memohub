from django import forms
from .models import Note
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError

class NoteForm(forms.ModelForm):
    class Meta:
        model = Note
        fields = ["title", "content"]

class RegisterForm(forms.Form):
    username = forms.CharField(max_length=150, help_text="")
    password = forms.CharField(
        widget=forms.PasswordInput,
        strip=False,
        help_text=""
    )

    def clean_password(self):
        password = self.cleaned_data["password"]

        #FIX:
        #validate_password(password)

        return password

    def save(self):
        user = User.objects.create_user(
            username=self.cleaned_data["username"],
            password=self.cleaned_data["password"]
        )
        return user
