from django.conf import settings
from django.db import models


class Profile(models.Model):
    DONOR = "doador"
    INSTITUTION = "instituicao"
    ROLE_CHOICES = [(DONOR, "Doador"), (INSTITUTION, "Instituição")]
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="profile")
    role = models.CharField("perfil", max_length=15, choices=ROLE_CHOICES, default=DONOR)
    organization_name = models.CharField("nome da instituição", max_length=120, blank=True)
    city = models.CharField("cidade", max_length=100, blank=True)
    description = models.TextField("sobre", blank=True)
    verified = models.BooleanField("instituição verificada", default=False)

    def __str__(self):
        return self.organization_name or self.user.get_full_name() or self.user.username


class Donation(models.Model):
    FOOD = "alimentos"
    CLOTHING = "vestuario"
    HYGIENE = "higiene"
    TOYS = "brinquedos"
    OTHER = "outros"
    CATEGORIES = [(FOOD, "Alimentos"), (CLOTHING, "Roupas e calçados"), (HYGIENE, "Higiene"), (TOYS, "Brinquedos"), (OTHER, "Outros")]
    AVAILABLE = "disponivel"
    ACCEPTED = "aceita"
    DELIVERED = "entregue"
    CANCELLED = "cancelada"
    STATUSES = [(AVAILABLE, "Disponível"), (ACCEPTED, "Aceita — combinar entrega"), (DELIVERED, "Entregue"), (CANCELLED, "Cancelada")]
    donor = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="donations")
    institution = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, related_name="received_donations", null=True, blank=True)
    title = models.CharField("o que você vai doar?", max_length=120)
    category = models.CharField("categoria", max_length=20, choices=CATEGORIES)
    quantity = models.CharField("quantidade", max_length=80)
    condition = models.CharField("estado", max_length=80, blank=True)
    description = models.TextField("descrição", blank=True)
    city = models.CharField("cidade", max_length=100)
    image = models.ImageField("foto", upload_to="doacoes/", blank=True)
    status = models.CharField("status", max_length=15, choices=STATUSES, default=AVAILABLE)
    created_at = models.DateTimeField("publicada em", auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return self.title


class Need(models.Model):
    institution = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="needs")
    title = models.CharField("o que está precisando?", max_length=120)
    category = models.CharField("categoria", max_length=20, choices=Donation.CATEGORIES)
    quantity = models.CharField("quantidade desejada", max_length=80, blank=True)
    description = models.TextField("detalhes", blank=True)
    active = models.BooleanField("ativa", default=True)
    created_at = models.DateTimeField("publicada em", auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return self.title


class Appointment(models.Model):
    donation = models.OneToOneField(Donation, on_delete=models.CASCADE, related_name="appointment")
    scheduled_for = models.DateTimeField("data e horário")
    location = models.CharField("local combinado", max_length=180)
    notes = models.CharField("observações", max_length=240, blank=True)
    updated_at = models.DateTimeField("atualizado em", auto_now=True)

    class Meta:
        ordering = ["scheduled_for"]

    def __str__(self):
        return f"Entrega de {self.donation} em {self.scheduled_for:%d/%m/%Y %H:%M}"
