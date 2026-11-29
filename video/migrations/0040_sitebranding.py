from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [("video", "0039_videobookmark_sort_position")]
    operations = [
        migrations.CreateModel(
            name="SiteBranding",
            fields=[
                ("id", models.PositiveSmallIntegerField(primary_key=True, default=1, editable=False, serialize=False)),
                ("site_name", models.CharField(max_length=120)),
                ("tagline", models.CharField(max_length=240)),
                ("headline", models.CharField(max_length=240)),
                ("subtitle", models.CharField(max_length=500)),
                ("logo", models.BinaryField(blank=True, default=bytes, editable=False)),
                ("favicon", models.BinaryField(blank=True, default=bytes, editable=False)),
                ("updated_at", models.DateTimeField(auto_now=True)),
            ],
            options={"constraints": [models.CheckConstraint(condition=models.Q(id=1), name="single_site_branding")]},
        ),
    ]
