from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [("video", "0040_sitebranding")]
    operations = [
        migrations.CreateModel(
            name="SiteAccessPolicy",
            fields=[
                ("id", models.PositiveSmallIntegerField(default=1, editable=False, primary_key=True, serialize=False)),
                ("private_portal", models.BooleanField(default=False)),
                ("allow_public_registration", models.BooleanField(default=False)),
            ],
            options={"constraints": [models.CheckConstraint(condition=models.Q(id=1), name="single_site_access_policy")]},
        ),
    ]
