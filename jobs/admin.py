from django.contrib import admin
from django.utils.html import mark_safe
from .models import Job

@admin.register(Job)
class JobAdmin(admin.ModelAdmin):
    list_display = (
        'title',
        'company',
        'job_type',
        'qualification',
        'location',
        'posted_date',
        'logo_preview',
    )

    list_filter = ('job_type', 'qualification')
    search_fields = ('title', 'company', 'location')

    readonly_fields = ('logo_preview',)

    def logo_preview(self, obj):
        if obj.company_logo:
            return mark_safe(
                f'<img src="{obj.company_logo.url}" width="40" height="40" style="object-fit:contain;" />'
            )
        return "No Logo"

    logo_preview.short_description = "Logo"
