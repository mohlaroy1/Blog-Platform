from django.shortcuts import render,redirect, get_object_or_404
from django.views import View
from django.contrib.auth import login, logout,authenticate
from django.contrib.auth.models import User
from django.contrib.auth.mixins import LoginRequiredMixin
from django.utils.text import slugify


from .models import Article, Tag

class HomeView(View):
    def get(self, request):
        articles = Article.objects.all().order_by('-created_at')
        return render(request,'home.html',{'articles':articles})

class RegisterView(View):
    def get(self,request):
        return render(request,'register.html')

    def post(self,request):
        username = request.POST.get('username')
        password = request.POST.get('password')
        password2 = request.POST.get('password2')

        if password != password2:
            context={
                'error': "Passwords don't match!",
            }
            return render(request,'register.html',context)

        if User.objects.filter(username=username).exists():
            context={
                'error': "Username already exists!",
            }
            return render(request,'register.html',context)

        user=User.objects.create_user(username=username,password=password)

        login(request,user)
        return redirect('home')


class LoginView(View):
    def get(self,request):
        return render(request,'login.html')

    def post(self,request):
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)

        if user:
            login(request,user)
            return redirect('home')
        return render(request,'login.html',{'error': 'Wrong username or password'})

def LogoutView(request):
    logout(request)
    return redirect('login')


class ArticleCreateView(LoginRequiredMixin,View):
    login_url = '/login'

    def get(self, request):
        tags=Tag.objects.all()
        context={
            'tags':tags,
        }
        return render(request,'article.html',context)


    def post(self,request):
        title = request.POST['title']
        context=request.POST['context']
        slug=slugify(title)

        article=Article.objects.create(
            title=title,
            slug=slug,
            context=context,
            author=request.user,
        )
        article.tags.set(request.POST.getlist('tags'))
        return redirect('article-detail', slug=article.slug)


class ArticleDetailView(View):
    def get(self, request, slug):
        article = get_object_or_404(Article,slug=slug)
        return render(request,'article_detail.html',{'article':article})


class MyArticlesView(LoginRequiredMixin,View):
    login_url = '/login/'

    def get(self, request):
        articles=Article.objects.filter(author=request.user).order_by('-created_at')
        return render(request,'my-articles.html',{'articles':articles})


class ArticleEditView(LoginRequiredMixin,View):
    login_url = '/login/'

    def get(self,request,slug):
        article = get_object_or_404(Article,slug=slug)
        if article.author!=request.user:
            return redirect('home')
        tags=Tag.objects.all()

        context={
            'article':article,
            'tags':tags,
        }
        return render(request,'article_edit.html',context)

    def post(self,request,slug):
        article = get_object_or_404(Article,slug=slug)
        if article.author!=request.user:
            return redirect('home')

        article.title = request.POST['title']
        article.context = request.POST['context']
        article.slug = request.POST['slug']
        article.tags.set(request.POST.getlist('tags'))
        article.save()
        return redirect('article-detail', slug=article.slug)


class ArticleDeleteView(LoginRequiredMixin,View):
    login_url = '/login/'

    def get(self, request, slug):
        article = get_object_or_404(Article,slug=slug)
        if article.author!=request.user:
            return redirect('home')
        return render (request,'article_delete.html',{'article':article})


    def post(self, request, slug):
        article = get_object_or_404(Article,slug=slug)
        if article.author!=request.user:
            return redirect('home')
        article.delete()
        return redirect('my-articles')









