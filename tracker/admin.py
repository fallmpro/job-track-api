from django.contrib import admin

from .models import Company, FollowUp, JobApplication


class FollowUpInline(admin.TabularInline):
    model = FollowUp
    extra = 0


@admin.register(Company)
class CompanyAdmin(admin.ModelAdmin):
    list_display = ("name", "city", "owner", "created_at")
    search_fields = ("name", "city")


@admin.register(JobApplication)
class JobApplicationAdmin(admin.ModelAdmin):
    list_display = ("position", "company", "status", "contract_type", "applied_at")
    list_filter = ("status", "contract_type", "source")
    search_fields = ("position", "company__name")
    inlines = [FollowUpInline]


@admin.register(FollowUp)
class FollowUpAdmin(admin.ModelAdmin):
    list_display = ("application", "date", "channel")
    list_filter = ("channel",)