from django import forms

from .models import Feedback, PollutionReport


class PollutionReportForm(forms.ModelForm):
    class Meta:
        model = PollutionReport
        fields = ["pollution_type", "description", "location", "image"]
        widgets = {
            "description": forms.Textarea(attrs={"rows": 4}),
            "location": forms.TextInput(attrs={"placeholder": "Enter area / address"}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for _, field in self.fields.items():
            field.widget.attrs["class"] = "form-control"


class ReportTrackForm(forms.Form):
    report_id = forms.CharField(max_length=30, label="Report ID")

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["report_id"].widget.attrs["class"] = "form-control"


class FeedbackForm(forms.ModelForm):
    report_id = forms.CharField(max_length=30, label="Report ID")

    class Meta:
        model = Feedback
        fields = ["report_id", "feedback_text", "rating"]
        widgets = {
            "feedback_text": forms.Textarea(attrs={"rows": 4}),
            "rating": forms.NumberInput(attrs={"min": 1, "max": 5}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for _, field in self.fields.items():
            field.widget.attrs["class"] = "form-control"

    def clean_report_id(self):
        report_id = self.cleaned_data["report_id"].strip()
        try:
            report = PollutionReport.objects.get(report_id=report_id)
        except PollutionReport.DoesNotExist as exc:
            raise forms.ValidationError("No report found with this Report ID.") from exc
        self.cleaned_data["report"] = report
        return report_id


class AdminStatusUpdateForm(forms.ModelForm):
    class Meta:
        model = PollutionReport
        fields = ["status"]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["status"].widget.attrs["class"] = "form-select"
