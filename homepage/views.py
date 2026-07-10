from django.contrib.auth.views import LoginView, LogoutView
from django.http import HttpResponse, HttpResponseRedirect
from django.shortcuts import render, resolve_url
from django.contrib.auth import login

def homepage(request):
    if request.user.is_authenticated:
        template = "homepage/dashboard.html"
    else:
        template = "homepage/index.html"

    if request.headers.get('HX-Request'):
        return render(request, template)
    return render(request, template)

class HTMXLoginView(LoginView):
    def get_template_names(self):
        if self.request.headers.get('HX-Request'):
            return ['homepage/partials/login_form.html']
        return ['homepage/dashboard.html']

    def form_valid(self, form):
        login(self.request, form.get_user())
        if self.request.headers.get('HX-Request'):
            response = HttpResponse()
            response['HX-Redirect'] = resolve_url(self.get_success_url())
            return response
        return HttpResponseRedirect(self.get_success_url())

class HTMXLogoutView(LogoutView):
    def get(self, request, *args, **kwargs):
        return self.post(request, *args, **kwargs)
