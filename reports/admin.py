from django.contrib import admin
from .models import Feedback, PollutionReport


@admin.register(PollutionReport)
class PollutionReportAdmin(admin.ModelAdmin):
	list_display = ("report_id", "pollution_type", "location", "status", "created_at")
	list_filter = ("status", "pollution_type", "created_at")
	search_fields = ("report_id", "location", "description")
	readonly_fields = ("report_id", "reporter_name", "created_at")


@admin.register(Feedback)
class FeedbackAdmin(admin.ModelAdmin):
	list_display = ("report", "rating", "created_at")
	search_fields = ("report__report_id",)
