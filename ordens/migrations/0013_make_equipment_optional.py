from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):
    dependencies = [
        ('ordens', '0012_piloto_jornada_contratual'),
    ]

    operations = [
        migrations.AlterField(
            model_name='ordemservico',
            name='equipamento',
            field=models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.PROTECT, related_name='ordens', to='equipamentos.equipamento'),
        ),
    ]
