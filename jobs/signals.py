from .models import Company, ActivityLog
from django.dispatch import receiver
from django.db.models.signals import post_save, pre_save


@receiver(post_save, sender=Company)
def company_log(sender, instance, created, *args, **kwargs):
    print(f'Log, {instance.name}, created-{created}')


@receiver(post_save, sender=Company)
def add_activity_log(sender, instance, created, *args, **kwargs):
    if created:
        action = 'created'
    elif created==False and instance.is_deleted==True:
        action = 'soft deleted'
    else:
        action = 'updated'

    ActivityLog.objects.create(company_name=instance.name, action=action)

@receiver(pre_save, sender=Company)
def log_fields_changed(sender, instance, *args, **kwargs):

    try:
        obj = Company.objects.filter(pk=instance.pk).first()
    except:
        print('Created now')

    if obj:
        for fields in instance._meta.concrete_fields:
            fields_name = fields.name

            old_value = getattr(obj, fields_name)
            new_value = getattr(instance, fields_name)

            if old_value!=new_value:
                ActivityLog.objects.create(company_name=instance.name, action=f'changed {fields_name} {old_value} ->> {new_value}')
                print(f'What changed {fields_name} {old_value} ->> {new_value}')
    else:
        print('Object created now')
        ActivityLog.objects.create(company_name=instance.name, action=f'created now')

