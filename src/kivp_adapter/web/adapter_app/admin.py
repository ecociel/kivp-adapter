from django.contrib import admin

from kivp_adapter.web.adapter_app.models import CanonicalSchema, MappingConfig, SubmissionRecord

admin.site.register(CanonicalSchema)
admin.site.register(MappingConfig)
admin.site.register(SubmissionRecord)
