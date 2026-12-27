from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from teams.models import Team


@login_required
def dashboard_view(request):
	template_name = "dashboard/dashboard.html"
	teams = Team.objects.all()

	context = {
		"teams": teams
	}
	return render(request, template_name, context)