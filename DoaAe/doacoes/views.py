from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render
from .forms import AppointmentForm, DonationForm, NeedForm, SignupForm
from .models import Appointment, Donation, Need, Profile


def home(request):
    qs = Donation.objects.filter(status=Donation.AVAILABLE).select_related("donor", "donor__profile")
    category = request.GET.get("categoria", "")
    city = request.GET.get("cidade", "").strip()
    query = request.GET.get("q", "").strip()
    if category:
        qs = qs.filter(category=category)
    if city:
        qs = qs.filter(city__icontains=city)
    if query:
        qs = qs.filter(Q(title__icontains=query) | Q(description__icontains=query) | Q(city__icontains=query))
    needs = Need.objects.filter(active=True).select_related("institution", "institution__profile")
    return render(request, "doacoes/home.html", {"donations": qs[:12], "needs": needs[:6], "categories": Donation.CATEGORIES, "category": category, "city": city, "query": query})


def signup(request):
    if request.user.is_authenticated:
        return redirect("dashboard")
    form = SignupForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        user = form.save()
        login(request, user)
        messages.success(request, "Conta criada! Boas-vindas ao DoaAê.")
        return redirect("dashboard")
    return render(request, "doacoes/form_page.html", {"form": form, "title": "Crie sua conta", "intro": "Faça parte de uma rede que aproxima doações de quem precisa.", "submit": "Criar conta", "signup": True})


@login_required
def dashboard(request):
    profile = request.user.profile
    if profile.role == Profile.INSTITUTION:
        donations = Donation.objects.filter(institution=request.user).select_related("donor")
        needs = Need.objects.filter(institution=request.user)
        return render(request, "doacoes/dashboard.html", {"profile": profile, "donations": donations, "needs": needs})
    donations = Donation.objects.filter(donor=request.user).select_related("institution")
    return render(request, "doacoes/dashboard.html", {"profile": profile, "donations": donations, "needs": []})


@login_required
def donation_create(request):
    if request.user.profile.role != Profile.DONOR:
        messages.error(request, "Somente contas de doador podem publicar ofertas.")
        return redirect("dashboard")
    form = DonationForm(request.POST or None, request.FILES or None)
    if request.method == "POST" and form.is_valid():
        donation = form.save(commit=False)
        donation.donor = request.user
        donation.save()
        messages.success(request, "Sua doação já está visível para as instituições.")
        return redirect("dashboard")
    return render(request, "doacoes/form_page.html", {"form": form, "title": "Ofereça uma doação", "intro": "Conte o que você tem para compartilhar. Sua cidade ajuda instituições próximas a encontrar sua oferta.", "submit": "Publicar doação"})


@login_required
def need_create(request):
    if request.user.profile.role != Profile.INSTITUTION:
        messages.error(request, "Esta função é exclusiva para instituições.")
        return redirect("dashboard")
    form = NeedForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        need = form.save(commit=False)
        need.institution = request.user
        need.save()
        messages.success(request, "Necessidade publicada. Doadores já podem encontrá-la.")
        return redirect("dashboard")
    return render(request, "doacoes/form_page.html", {"form": form, "title": "Publique uma necessidade", "intro": "Ajude doadores a entender o que sua instituição precisa neste momento.", "submit": "Publicar necessidade"})


@login_required
def appointment_set(request, pk):
    donation = get_object_or_404(Donation, pk=pk)
    if donation.status != Donation.ACCEPTED or request.user.id not in (donation.donor_id, donation.institution_id):
        messages.error(request, "Este agendamento está disponível apenas para as pessoas envolvidas em uma doação aceita.")
        return redirect("dashboard")
    appointment = getattr(donation, "appointment", None)
    form = AppointmentForm(request.POST or None, instance=appointment)
    if request.method == "POST" and form.is_valid():
        appointment = form.save(commit=False)
        appointment.donation = donation
        appointment.save()
        messages.success(request, "Agendamento salvo. A outra pessoa já pode ver os detalhes no painel.")
        return redirect("dashboard")
    counterpart = donation.institution if request.user.id == donation.donor_id else donation.donor
    counterpart_name = counterpart.get_full_name() or counterpart.username
    return render(request, "doacoes/form_page.html", {"form": form, "title": "Combinar entrega", "intro": f"Defina com {counterpart_name} quando e onde a doação será entregue.", "submit": "Salvar agendamento"})


@login_required
def donation_action(request, pk, action):
    donation = get_object_or_404(Donation, pk=pk)
    if request.method != "POST":
        return redirect("dashboard")
    profile = request.user.profile
    if action == "accept" and profile.role == Profile.INSTITUTION and donation.status == Donation.AVAILABLE:
        donation.status, donation.institution = Donation.ACCEPTED, request.user
        donation.save(update_fields=["status", "institution", "updated_at"])
        messages.success(request, "Doação aceita! Entre em contato com o doador para combinar a entrega.")
    elif action == "delivered" and donation.institution_id == request.user.id:
        donation.status = Donation.DELIVERED
        donation.save(update_fields=["status", "updated_at"])
        messages.success(request, "Entrega registrada. Obrigado por fazer essa conexão acontecer!")
    elif action == "cancel" and donation.donor_id == request.user.id and donation.status == Donation.AVAILABLE:
        donation.status = Donation.CANCELLED
        donation.save(update_fields=["status", "updated_at"])
        messages.success(request, "Oferta encerrada.")
    else:
        messages.error(request, "Não foi possível realizar esta ação.")
    return redirect("dashboard")


def projeto_home(request):
    return redirect("home")
