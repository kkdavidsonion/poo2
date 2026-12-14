from django.contrib import admin
from django.urls import path
from django.contrib.auth import views as auth_views
from django.conf import settings
from django.conf.urls.static import static
from doacoes.forms import LoginForm

from doacoes.views import home, projeto_home, signup, dashboard, donation_create, need_create, donation_action, appointment_set

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", home, name="home"),
    path("projeto/", projeto_home, name="projeto_home"),
    path("cadastro/", signup, name="signup"),
    path("entrar/", auth_views.LoginView.as_view(template_name="doacoes/form_page.html", authentication_form=LoginForm, extra_context={"title": "Bem-vindo de volta", "intro": "Entre para acompanhar doações e necessidades.", "submit": "Entrar"}), name="login"),
    path("sair/", auth_views.LogoutView.as_view(), name="logout"),
    path("painel/", dashboard, name="dashboard"),
    path("doacoes/nova/", donation_create, name="donation_create"),
    path("necessidades/nova/", need_create, name="need_create"),
    path("doacoes/<int:pk>/agendamento/", appointment_set, name="appointment_set"),
    path("doacoes/<int:pk>/<str:action>/", donation_action, name="donation_action"),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

