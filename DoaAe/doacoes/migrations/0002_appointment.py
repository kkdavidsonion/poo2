import django.db.models.deletion
from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [("doacoes", "0001_initial")]
    operations = [migrations.CreateModel(name="Appointment", fields=[
        ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
        ("scheduled_for", models.DateTimeField(verbose_name="data e horário")),
        ("location", models.CharField(max_length=180, verbose_name="local combinado")),
        ("notes", models.CharField(blank=True, max_length=240, verbose_name="observações")),
        ("updated_at", models.DateTimeField(auto_now=True, verbose_name="atualizado em")),
        ("donation", models.OneToOneField(on_delete=django.db.models.deletion.CASCADE, related_name="appointment", to="doacoes.donation")),
    ], options={"ordering": ["scheduled_for"]})]
