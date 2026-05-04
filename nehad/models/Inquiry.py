from django.db import models


class InquiryType (models.TextChoices):
    INFO = 'INFO', 'Info'
    RESERVATION = 'RESERVATION', 'Reservation'
    RECOMMENDATION = 'RECOMMENDATION', 'Recommendation'
    COMPLAINT = 'COMPLAINT', 'Complaint'


class InquiryStatus (models.TextChoices):
    UNREAD = 'UNREAD', 'Unread'
    READ = 'READ', 'Read'


class Inquiry(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    name = models.CharField(max_length=50)
    email = models.EmailField(null=True, blank=True)
    mobile = models.CharField(max_length=11, null=True, blank=True)
    body = models.TextField()
    status = models.CharField(max_length=10, choices=InquiryStatus.choices, default=InquiryStatus.UNREAD)
    inquiry_type = models.CharField(max_length=14, choices=InquiryType.choices)

    def __str__(self):
        return f'{self.name}: {self.body}'