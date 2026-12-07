from django.urls import path

from .api_views import (
    EcoFeatureListAPIView,
    ProductAdminReviewAPIView,
    ProductDetailAPIView,
    ProductEditAPIView,
    ProductListAPIView,
    ProductMineAPIView,
    ProductMineDetailAPIView,
    ProductVerificationDetailAPIView,
    ProductVerificationQueueAPIView,
)


app_name = "products_api"

urlpatterns = [
    path("", ProductListAPIView.as_view(), name="list"),
    path("mine/", ProductMineAPIView.as_view(), name="mine"),
    path("mine/<uuid:product_id>/", ProductMineDetailAPIView.as_view(), name="mine-detail"),
    path("mine/<uuid:product_id>/edit/", ProductEditAPIView.as_view(), name="mine-edit"),
    path(
        "verifikasi/",
        ProductVerificationQueueAPIView.as_view(),
        name="verification-queue-id",
    ),
    path(
        "admin/verification/",
        ProductVerificationQueueAPIView.as_view(),
        name="verification-queue",
    ),
    path(
        "admin/verification/<uuid:product_id>/",
        ProductVerificationDetailAPIView.as_view(),
        name="verification-detail",
    ),
    path("eco-features/", EcoFeatureListAPIView.as_view(), name="eco-features"),
    path("<uuid:product_id>/edit/", ProductEditAPIView.as_view(), name="edit"),
    path(
        "<uuid:product_id>/tinjau/",
        ProductAdminReviewAPIView.as_view(),
        name="review-admin",
    ),
    path("<uuid:product_id>/", ProductDetailAPIView.as_view(), name="detail"),
]
