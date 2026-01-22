from django.db import models

class Job(models.Model):

    JOB_TYPE_CHOICES = [
        ('on-campus', 'On Campus'),
        ('off-campus', 'Off Campus'),
        ('government', 'Government'),
    ]

    QUALIFICATION_CHOICES = [
        ('10th', '10th Pass'),
        ('12th', '12th Pass'),
        ('graduate', 'Graduate'),
        ('postgraduate', 'Post Graduate'),
    ]

    title = models.CharField(max_length=200)
    company = models.CharField(max_length=200)

    company_logo = models.ImageField(
        upload_to='company_logos/',
        blank=True,
        null=True
    )

    description = models.TextField()
    job_type = models.CharField(max_length=20, choices=JOB_TYPE_CHOICES)
    qualification = models.CharField(max_length=20, choices=QUALIFICATION_CHOICES)
    location = models.CharField(max_length=100)
    apply_link = models.URLField()

    # last_date = models.DateField()   # ✅ NEW FIELD

    posted_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
