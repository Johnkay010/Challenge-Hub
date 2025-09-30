from django.contrib.auth.models import AbstractUser
from django.db import models
from django.utils import timezone

class User(AbstractUser):
    # Your custom role flag (separate from superuser/staff)
    is_admin = models.BooleanField(default=False)

    def __str__(self):
        return self.username

class Challenge(models.Model):
    title = models.CharField(max_length=255)
    description = models.TextField()
    file = models.FileField(upload_to='challenges/', null=True, blank=True)
    created_by = models.ForeignKey('core.User', on_delete=models.CASCADE, related_name='challenges_created')
    created_at = models.DateTimeField(auto_now_add=True)
    # how long a user has after accepting (e.g., “2:00:00” for 2 hours)
    time_limit = models.DurationField(help_text="Duration a user has after acceptance (e.g. '2:00:00' for 2 hours)")

    def __str__(self):
        return self.title

class AcceptedChallenge(models.Model):
    user = models.ForeignKey('core.User', on_delete=models.CASCADE, related_name='accepted_challenges')
    challenge = models.ForeignKey(Challenge, on_delete=models.CASCADE, related_name='acceptances')
    accepted_at = models.DateTimeField(auto_now_add=True)
    deadline = models.DateTimeField(blank=True, null=True)
    submitted_file = models.FileField(upload_to='submissions/', null=True, blank=True)

    class Meta:
        unique_together = ('user', 'challenge')

    def save(self, *args, **kwargs):
        # Set deadline on first save based on challenge time_limit
        if not self.pk and not self.deadline:
            self.deadline = timezone.now() + self.challenge.time_limit
        super().save(*args, **kwargs)

    def time_left(self):
        if self.deadline:
            return self.deadline - timezone.now()
        return None

    def __str__(self):
        return f'{self.user} → {self.challenge}'
