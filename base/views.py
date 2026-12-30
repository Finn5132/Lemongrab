from django.shortcuts import render
from django.views import View


class IndexView(View):
	template_name = "base/index.html"

	def get(self, request):
		return render(request, self.template_name)

	# def post(self, request, *args, **kwargs):
	# 	pass