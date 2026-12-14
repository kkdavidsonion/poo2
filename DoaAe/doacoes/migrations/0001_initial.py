import django.db.models.deletion
from django.conf import settings
from django.db import migrations, models


class Migration(migrations.Migration):
    initial = True
    dependencies = [migrations.swappable_dependency(settings.AUTH_USER_MODEL)]
    operations = [
        migrations.CreateModel(name="Profile", fields=[
            ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
            ("role", models.CharField(choices=[("doador", "Doador"), ("instituicao", "Instituição")], default="doador", max_length=15, verbose_name="perfil")),
            ("organization_name", models.CharField(blank=True, max_length=120, verbose_name="nome da instituição")),
            ("city", models.CharField(blank=True, max_length=100, verbose_name="cidade")),
            ("description", models.TextField(blank=True, verbose_name="sobre")),
            ("verified", models.BooleanField(default=False, verbose_name="instituição verificada")),
            ("user", models.OneToOneField(on_delete=django.db.models.deletion.CASCADE, related_name="profile", to=settings.AUTH_USER_MODEL)),
        ]),
        migrations.CreateModel(name="Donation", fields=[
            ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
            ("title", models.CharField(max_length=120, verbose_name="o que você vai doar?")),
            ("category", models.CharField(choices=[("alimentos", "Alimentos"), ("vestuario", "Roupas e calçados"), ("higiene", "Higiene"), ("brinquedos", "Brinquedos"), ("outros", "Outros")], max_length=20, verbose_name="categoria")),
            ("quantity", models.CharField(max_length=80, verbose_name="quantidade")),
            ("condition", models.CharField(blank=True, max_length=80, verbose_name="estado")),
            ("description", models.TextField(blank=True, verbose_name="descrição")),
            ("city", models.CharField(max_length=100, verbose_name="cidade")),
            ("image", models.ImageField(blank=True, upload_to="doacoes/", verbose_name="foto")),
            ("status", models.CharField(choices=[("disponivel", "Disponível"), ("aceita", "Aceita — combinar entrega"), ("entregue", "Entregue"), ("cancelada", "Cancelada")], default="disponivel", max_length=15, verbose_name="status")),
            ("created_at", models.DateTimeField(auto_now_add=True, verbose_name="publicada em")),
            ("updated_at", models.DateTimeField(auto_now=True)),
            ("donor", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="donations", to=settings.AUTH_USER_MODEL)),
            ("institution", models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, related_name="received_donations", to=settings.AUTH_USER_MODEL)),
        ], options={"ordering": ["-created_at"]}),
        migrations.CreateModel(name="Need", fields=[
            ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
            ("title", models.CharField(max_length=120, verbose_name="o que está precisando?")),
            ("category", models.CharField(choices=[("alimentos", "Alimentos"), ("vestuario", "Roupas e calçados"), ("higiene", "Higiene"), ("brinquedos", "Brinquedos"), ("outros", "Outros")], max_length=20, verbose_name="categoria")),
            ("quantity", models.CharField(blank=True, max_length=80, verbose_name="quantidade desejada")),
            ("description", models.TextField(blank=True, verbose_name="detalhes")),
            ("active", models.BooleanField(default=True, verbose_name="ativa")),
            ("created_at", models.DateTimeField(auto_now_add=True, verbose_name="publicada em")),
            ("institution", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="needs", to=settings.AUTH_USER_MODEL)),
        ], options={"ordering": ["-created_at"]}),
    ]
