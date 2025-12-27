from django.contrib import admin
from django.urls import path, include
from django.views.generic import RedirectView

urlpatterns = [
    path('', RedirectView.as_view(url='/scm/', permanent=False)),
    path('scm/', include('scmapp.urls')),
    path('admin/', admin.site.urls),
]
