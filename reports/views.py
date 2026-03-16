from django.contrib import messages
from django.contrib.admin.views.decorators import staff_member_required
from django.shortcuts import get_object_or_404, redirect, render

from .forms import AdminStatusUpdateForm, FeedbackForm, PollutionReportForm, ReportTrackForm
from .models import PollutionReport


def home(request):
	recent_reports = PollutionReport.objects.all()[:5]
	context = {"recent_reports": recent_reports}
	return render(request, "reports/home.html", context)


def submit_report(request):
	if request.method == "POST":
		form = PollutionReportForm(request.POST, request.FILES)
		if form.is_valid():
			report = form.save(commit=False)
			# Enforce anonymity by always using Unknown.
			report.reporter_name = "Unknown"
			report.save()
			messages.success(
				request,
				f"Report submitted successfully. Your Report ID is {report.report_id}",
			)
			return redirect("track_report", report_id=report.report_id)
	else:
		form = PollutionReportForm()

	return render(request, "reports/submit_report.html", {"form": form})


def track_report_by_form(request):
	if request.method == "POST":
		form = ReportTrackForm(request.POST)
		if form.is_valid():
			report_id = form.cleaned_data["report_id"].strip()
			return redirect("track_report", report_id=report_id)
	else:
		form = ReportTrackForm()

	return render(request, "reports/track_report_form.html", {"form": form})


def track_report(request, report_id):
	report = get_object_or_404(PollutionReport, report_id=report_id)
	context = {"report": report, "has_feedback": hasattr(report, "feedback")}
	return render(request, "reports/report_status.html", context)


def public_reports(request):
	reports = PollutionReport.objects.all()[:25]
	return render(request, "reports/public_reports.html", {"reports": reports})


def submit_feedback(request):
	if request.method == "POST":
		form = FeedbackForm(request.POST)
		if form.is_valid():
			report = form.cleaned_data["report"]
			if report.status != PollutionReport.STATUS_RESOLVED:
				messages.error(request, "Feedback can only be submitted for resolved reports.")
			elif hasattr(report, "feedback"):
				messages.warning(request, "Feedback has already been submitted for this report.")
			else:
				feedback = form.save(commit=False)
				feedback.report = report
				feedback.save()
				messages.success(request, "Thank you. Your feedback has been submitted.")
				return redirect("track_report", report_id=report.report_id)
	else:
		form = FeedbackForm()

	return render(request, "reports/submit_feedback.html", {"form": form})


@staff_member_required
def admin_home(request):
	stats = {
		"total": PollutionReport.objects.count(),
		"pending": PollutionReport.objects.filter(status=PollutionReport.STATUS_PENDING).count(),
		"under_review": PollutionReport.objects.filter(status=PollutionReport.STATUS_UNDER_REVIEW).count(),
		"resolved": PollutionReport.objects.filter(status=PollutionReport.STATUS_RESOLVED).count(),
	}
	return render(request, "reports/admin_home.html", {"stats": stats})


@staff_member_required
def admin_dashboard(request):
	reports = PollutionReport.objects.all()
	editing_report = None
	status_form = None

	if request.method == "POST":
		action = request.POST.get("action")
		report_id = request.POST.get("report_id")
		report = get_object_or_404(PollutionReport, id=report_id)

		if action == "delete":
			report.delete()
			messages.success(request, "Report deleted successfully.")
			return redirect("admin_dashboard")

		if action == "update_status":
			status_form = AdminStatusUpdateForm(request.POST, instance=report)
			if status_form.is_valid():
				status_form.save()
				messages.success(request, "Report status updated.")
				return redirect("admin_dashboard")
			editing_report = report

	if request.GET.get("edit"):
		editing_report = get_object_or_404(PollutionReport, id=request.GET.get("edit"))
		status_form = AdminStatusUpdateForm(instance=editing_report)

	context = {
		"reports": reports,
		"editing_report": editing_report,
		"status_form": status_form,
	}
	return render(request, "reports/admin_dashboard.html", context)
