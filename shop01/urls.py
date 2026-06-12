from django.urls import path
from . import views

app_name = "shop01"

urlpatterns = [
    path("", views.LoginView.as_view(), name="login"),
    path("login/", views.LoginView.as_view(), name="login"),
    path('registerUser/', views.RegisterUserView.as_view(), name='registerUser'),
    path('registerUserConfirm/', views.RegisterUserConfirmView.as_view(), name='registerUserConfirm'),
    path("main/", views.MainView.as_view(), name="main"),
    ]

#     path("board/", views.IndexView.as_view(), name="index"),
#     path("articleCreate/", views.ArticleCreate.as_view(), name="article_create"),
#     
