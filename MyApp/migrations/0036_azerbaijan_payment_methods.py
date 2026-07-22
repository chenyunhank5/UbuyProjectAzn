from django.db import migrations, models


def normalize_withdrawal_methods(apps, schema_editor):
    Profile = apps.get_model("MyApp", "Profile")
    Profile.objects.exclude(withdrawal_method="bank_transfer").update(withdrawal_method="bank_transfer")


class Migration(migrations.Migration):

    dependencies = [
        ("MyApp", "0035_missionrecord_matched_at"),
    ]

    operations = [
        migrations.AddField(
            model_name="globalsettings",
            name="global_bank_account_name",
            field=models.CharField(blank=True, default="", max_length=120),
        ),
        migrations.AddField(
            model_name="globalsettings",
            name="global_bank_iban",
            field=models.CharField(blank=True, default="", max_length=64),
        ),
        migrations.AddField(
            model_name="globalsettings",
            name="global_bank_name",
            field=models.CharField(blank=True, default="", max_length=120),
        ),
        migrations.AddField(
            model_name="rechargerequest",
            name="payment_method",
            field=models.CharField(
                choices=[("bank_transfer", "Bank Transfer"), ("qr", "AniPay / Bank QR")],
                default="bank_transfer",
                max_length=20,
            ),
        ),
        migrations.AlterField(
            model_name="profile",
            name="withdrawal_method",
            field=models.CharField(
                blank=True,
                choices=[("bank_transfer", "Bank Transfer")],
                default="bank_transfer",
                max_length=50,
                null=True,
            ),
        ),
        migrations.RunPython(normalize_withdrawal_methods, migrations.RunPython.noop),
    ]
