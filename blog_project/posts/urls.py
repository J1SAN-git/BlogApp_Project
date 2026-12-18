from django.urls import path

from .views import PostDetailView,PostListView

app_name = "posts"
urlpatterns = [
    path("<int:pk>/",PostDetailView.as_view(),name="post_detail"),
    path("",PostListView.as_view(),name="post_list"),
]