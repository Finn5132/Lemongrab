from django.contrib.auth.decorators import login_required
from django.shortcuts import render


@login_required
def dashboard_view(request):
	template_name = "dashboard/dashboard.html"
	return render(request, template_name)