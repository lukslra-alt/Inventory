from django.urls import path

from . import views

urlpatterns = [
    path("", views.stock_check, name="stock_check"),
    path("mismatches/", views.mismatch_report, name="stock_check_mismatches"),
    path("reset/", views.reset_checks, name="stock_check_reset"),
    path("restore/", views.restore_product, name="stock_check_restore"),
]
