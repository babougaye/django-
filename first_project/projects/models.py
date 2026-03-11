from django.db import models

# Create your models here.
from django.db import models
from accounts.models import CustomUser
from django.utils import timezone

class Project(models.Model):
    ANALYSIS_CHOICES = [
        ('classification', 'Classification'),
        ('clustering', 'Clustering'),
        ('regression', 'Regression'),
        ('nlp', 'Natural Language Processing'),
        ('other', 'Autre'),
    ]

    title = models.CharField(max_length=200)
    description = models.TextField()
    analysis_type = models.CharField(max_length=50, choices=ANALYSIS_CHOICES)
    created_by = models.ForeignKey(CustomUser, on_delete=models.CASCADE, related_name='created_projects')
    created_at = models.DateTimeField(default=timezone.now)
    is_completed = models.BooleanField(default=False)

    def __str__(self):
        return self.title

class Notebook(models.Model):
    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name='notebooks')
    file = models.FileField(upload_to='notebooks/')
    author = models.ForeignKey(CustomUser, on_delete=models.CASCADE)
    description = models.TextField()
    uploaded_at = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return f"Notebook for {self.project.title} by {self.author.email}"

class Collaboration(models.Model):
    ROLE_CHOICES = [
        ('student', 'Etudiant'),
        ('researcher', 'Chercheur'),
    ]

    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE, related_name='collaborations')
    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name='collaborators')
    role = models.CharField(max_length=20, choices=ROLE_CHOICES)
    is_accepted = models.BooleanField(default=False)
    joined_at = models.DateTimeField(default=timezone.now)

    class Meta:
        unique_together = ['user', 'project']

    def __str__(self):
        return f"{self.user.email} - {self.project.title}"

class Rating(models.Model):
    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name='ratings')
    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE, related_name='ratings')
    stars = models.PositiveSmallIntegerField(choices=[(i, i) for i in range(1, 6)])
    comment = models.TextField()
    created_at = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return f"{self.stars} stars by {self.user.email} for {self.project.title}"