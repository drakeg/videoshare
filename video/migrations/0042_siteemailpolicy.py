from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [("video", "0041_siteaccesspolicy")]
    operations = [
        migrations.CreateModel(
            name="SiteEmailPolicy",
            fields=[
                ("id", models.PositiveSmallIntegerField(default=1, editable=False, primary_key=True, serialize=False)),
                ("enabled", models.BooleanField(default=False)),
            ],
            options={"constraints": [models.CheckConstraint(condition=models.Q(id=1), name="single_site_email_policy")]},
        ),
    ]
