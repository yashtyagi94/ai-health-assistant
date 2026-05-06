from django.urls import path
from .views import UploadReportView, ReportListView, ReportDetailView

urlpatterns = [
    path('upload/',UploadReportView.as_view(), name = 'upload-report'),
    path('', ReportListView.as_view(), name = 'report-list'),
    path('<int:pk>/',ReportDetailView.as_view(), name = 'report-detail'),
]