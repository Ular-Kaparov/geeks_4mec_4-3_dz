from django.shortcuts import render
from .models import SiteSetting

# Create your views here.
def site_setting_view(request):
    settings = SiteSetting.objects.first()
    return render(request, 'index.html', {'settings': settings})