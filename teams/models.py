from django.db import models
from django.contrib.auth.models import User


class Team(models.Model):
	name = models.CharField(max_length=70, blank=False, null=False)
	description = models.TextField(max_length=500, blank=True, null=True)
	created_at = models.DateField(auto_now_add=True)
	# owner = models.ForeignKey(User, on_delete=models.SET_NULL, blank=False, null=True)
	# members = models.ListField()

	def __str__(self):
		return f"{self.pk}:{self.name}"