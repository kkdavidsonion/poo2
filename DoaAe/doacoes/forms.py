from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.models import User
from .models import Appointment, Donation, Need, Profile


class LoginForm(AuthenticationForm):
    username = forms.CharField(label="Nome de usuário")
    password = forms.CharField(label="Senha", widget=forms.PasswordInput)


class SignupForm(UserCreationForm):
    email = forms.EmailField(label="E-mail")
    role = forms.ChoiceField(label="Quero me cadastrar como", choices=Profile.ROLE_CHOICES, widget=forms.RadioSelect)
    organization_name = forms.CharField(label="Nome da instituição", required=False)
    city = forms.CharField(label="Cidade", max_length=100)

    class Meta:
        model = User
        fields = ("first_name", "last_name", "email", "username", "role", "organization_name", "city", "password1", "password2")
        labels = {"first_name": "Nome", "last_name": "Sobrenome", "username": "Nome de usuário", "password1": "Senha", "password2": "Confirme a senha"}

    def clean(self):
        data = super().clean()
        if data.get("role") == Profile.INSTITUTION and not data.get("organization_name"):
            self.add_error("organization_name", "Informe o nome da instituição.")
        return data

    def save(self, commit=True):
        user = super().save(commit)
        if commit:
            Profile.objects.create(user=user, role=self.cleaned_data["role"], organization_name=self.cleaned_data.get("organization_name", ""), city=self.cleaned_data["city"])
        return user


class DonationForm(forms.ModelForm):
    class Meta:
        model = Donation
        fields = ("title", "category", "quantity", "condition", "city", "description", "image")
        widgets = {"description": forms.Textarea(attrs={"rows": 4})}


class NeedForm(forms.ModelForm):
    class Meta:
        model = Need
        fields = ("title", "category", "quantity", "description")
        widgets = {"description": forms.Textarea(attrs={"rows": 4})}


class AppointmentForm(forms.ModelForm):
    scheduled_for = forms.DateTimeField(label="Data e horário", input_formats=["%Y-%m-%dT%H:%M"], widget=forms.DateTimeInput(format="%Y-%m-%dT%H:%M", attrs={"type": "datetime-local"}))

    class Meta:
        model = Appointment
        fields = ("scheduled_for", "location", "notes")
