from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from rest_framework.routers import DefaultRouter
from reports.views import ReportViewSet
from reports import views as report_views  # ✅ Import frontend views

router = DefaultRouter()
router.register(r'reports', ReportViewSet)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)),
    
    # ✅ Frontend views (add these)
    path('', report_views.home, name='home'),
    path('map/', report_views.map_view, name='map'),
    path('my-reports/', report_views.my_reports, name='my_reports'),
    path('report-fault/', report_views.report_fault, name='report_fault'),
    path('submit-report/', report_views.submit_report, name='submit_report'),
    path('api/faults/', report_views.get_faults, name='get_faults'),
    path('api/submit/', report_views.api_submit_report, name='api_submit'),
]

# Serve media files in development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)