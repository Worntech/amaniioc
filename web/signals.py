# web/signals.py
from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Staff
from django.contrib.auth.models import Group, Permission
from django.db.models.signals import post_migrate
from django.dispatch import receiver

@receiver(post_save, sender=Staff)
def sync_staff_role_to_user_group(sender, instance: Staff, **kwargs):
    if not instance.user:
        return

    if instance.role:
        # weka user kwenye group hiyo (role)
        instance.user.groups.set([instance.role])
    else:
        # kama role imeondolewa
        instance.user.groups.clear()
        


@receiver(post_migrate)
def create_clinic_examination_role(sender, **kwargs):
    if sender.name != "web":
        return

    group, _ = Group.objects.get_or_create(name="Clinic Examination")

    needed_permissions = [
        "clinic_examination",
        "visit_register",
        "opd_visit_list",
        "clinic_list",
    ]

    perms = Permission.objects.filter(
        content_type__app_label="web",
        codename__in=needed_permissions,
    )

    group.permissions.add(*perms)
