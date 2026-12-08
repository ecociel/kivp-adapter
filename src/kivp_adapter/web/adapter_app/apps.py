from django.apps import AppConfig


class AdapterAppConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "kivp_adapter.web.adapter_app"
    label = "adapter_app"
