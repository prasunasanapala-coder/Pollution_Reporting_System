from django.db import models
from django.utils import timezone
import random
import string


def generate_report_id():
	"""Generate a human-friendly unique report identifier."""
	prefix = "APR"
	timestamp = timezone.now().strftime("%Y%m%d")
	random_code = "".join(random.choices(string.ascii_uppercase + string.digits, k=5))
	return f"{prefix}-{timestamp}-{random_code}"


class PollutionReport(models.Model):
	STATUS_PENDING = "Pending"
	STATUS_UNDER_REVIEW = "Under Review"
	STATUS_RESOLVED = "Resolved"

	STATUS_CHOICES = [
		(STATUS_PENDING, "Pending"),
		(STATUS_UNDER_REVIEW, "Under Review"),
		(STATUS_RESOLVED, "Resolved"),
	]

	POLLUTION_TYPE_CHOICES = [
		("Air Pollution", "Air Pollution"),
		("Water Pollution", "Water Pollution"),
		("Garbage Dumping", "Garbage Dumping"),
		("Noise Pollution", "Noise Pollution"),
		("Industrial Waste", "Industrial Waste"),
		("Other", "Other"),
	]

	report_id = models.CharField(max_length=30, unique=True, editable=False)
	reporter_name = models.CharField(max_length=100, default="Unknown")
	pollution_type = models.CharField(max_length=50, choices=POLLUTION_TYPE_CHOICES)
	description = models.TextField()
	location = models.CharField(max_length=255)
	image = models.ImageField(upload_to="report_images/")
	status = models.CharField(max_length=20, choices=STATUS_CHOICES, default=STATUS_PENDING)
	created_at = models.DateTimeField(auto_now_add=True)

	class Meta:
		ordering = ["-created_at"]

	def save(self, *args, **kwargs):
		if not self.report_id:
			self.report_id = generate_report_id()
			while PollutionReport.objects.filter(report_id=self.report_id).exists():
				self.report_id = generate_report_id()
		super().save(*args, **kwargs)

	def __str__(self):
		return f"{self.report_id} - {self.pollution_type}"


class Feedback(models.Model):
	report = models.OneToOneField(PollutionReport, on_delete=models.CASCADE, related_name="feedback")
	feedback_text = models.TextField()
	rating = models.PositiveSmallIntegerField(default=5)
	created_at = models.DateTimeField(auto_now_add=True)

	class Meta:
		ordering = ["-created_at"]

	def __str__(self):
		return f"Feedback for {self.report.report_id}"
