# Create your views here.

from django.shortcuts import render
from django.shortcuts import redirect
from django.views import generic
from django.views.generic import View
from shop01.models import account_user
from shop01.models import shopping_category
from shop01.models import shopping_item
from shop01.models import shopping_itemsincart
from shop01.models import shopping_purchase
from shop01.models import shopping_purchasedetail
from shop01.models import administrator_admin
from shop01.forms import ArticleCreateForm
from django import forms
from django.contrib.auth import authenticate, login
from django.contrib.auth.models import User

class IndexView(View):
    def get(self, request, *args, **kwargs):
        queryset = Article.objects.all().order_by("-created_at")
        form = ArticleCreateForm()
        context = {
            "form": form,
            "article_list": queryset,
        }
        return render(request, "shop01/board.html", context)


class ArticleCreate(View):
    def get(self, request, *args, **kwargs):  
        form = ArticleCreateForm()
        queryset = Article.objects.all().order_by("-created_at")
        context = {
            "form": form,
            "article_list": queryset,
        }
        return render(request, "shop01/board.html",context)

    def post(self, request, *args, **kwargs):
        form = ArticleCreateForm(request.POST)
        if not form.is_valid():
            queryset=Article.objects.all().order_by("-created_at")
            context={
                "form": form,
                "article_list":queryset,
            }
            return render(request, "shop01/board.html",context)
        article=Article()
        article.name=request.POST["name"]
        article.content=request.POST["content"]
        article.password=request.POST["password"]
        article.save()
        return redirect("shop01:index")
        #queryset=Article.objects.all()
        #form = ArticleCreateForm()

class LoginView(View):
    def get(self, request, *args, **kwargs):
        return render(request, "shop01/login.html")

    def post(self, request, *args, **kwargs):
        user_id = request.POST.get("user_id")
        password = request.POST.get("password")

        user = authenticate(user_id=user_id, password=password)
        
        if user is not None:
            login(request, user)
            return render(request, "shop01/login_success.html", {"user": user})
        else:
            context = {
                "error": "ユーザーIDまたはパスワードが違います。"
            }
            return render(request, "shop01/login.html", context)

class RegisterUserView(View):
    def get(self, request, *args, **kwargs):
        return render(request, "shop01/registerUser.html")

    def post(self, request, *args, **kwargs):
        user_id = request.POST.get("user_id")
        password = request.POST.get("password")

        if User.objects.filter(user_id=user_id).exists():
            context = {
                "error": "そのユーザーIDはすでに使われています。"
            }
            return render(request, "shop01/registerUser.html", context)
        
        User.objects.create_user(user_id=user_id, password=password)
        return redirect("shop01:login")
    
class RegisterUserConfirmView(View):
    def get(self, request, *args, **kwargs):
        return render(request, "shop01/registerUserConfirm.html")

    def post(self, request, *args, **kwargs):
        user_id = request.POST.get("user_id")
        password = request.POST.get("password")
        username = request.POST.get("username")
        address = request.POST.get("address")
        
        return render(request, "shop01/registerUserConfirm.html", {
            "user_id": user_id,
            "password": password,
            "name": username,
            "address": address,
            })

#class MainView(View):
