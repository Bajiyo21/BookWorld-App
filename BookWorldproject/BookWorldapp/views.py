from django.shortcuts import render, redirect
from django.forms import ModelForm
from .models import Book
from django.db.models import Q
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required
import requests
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json

class BookForm(ModelForm):
    class Meta:
        model = Book
        fields = ['title', 'author', 'price','genre', 'image','imageurl']

@login_required(login_url='login')
def home(request):
    return render(request, "home.html")

@login_required(login_url='login')
def about(request):
    return render(request, "about.html")

@login_required(login_url='login')
def service(request):
    return render(request, "service.html")

@login_required(login_url='login')
def contact(request):
    return render(request, "contacts.html")

@login_required(login_url='login')
def books(request):
    books = Book.objects.all()

    genre = request.GET.get("genre")
    if genre:
        books = books.filter(genre=genre)

    DEFAULT_GENRES = [
        "Fantasy",
        "Romance",
        "Mystery",
        "Technology",
        "Education",
    ]

    user_genres = list(
        Book.objects.values_list("genre", flat=True).exclude(genre="").distinct()
    )

    genres = sorted(set(DEFAULT_GENRES + user_genres))

    return render(request, "home.html", {
        "books": books,
        "genres": genres,
    })
@login_required(login_url='login')
def add_book(request):
    if request.method == "POST":
        form = BookForm(request.POST, request.FILES)

        if form.is_valid():
            book = form.save(commit=False)

            if request.user.is_authenticated:
                book.owner = request.user

            book.save()
            return redirect('home')

    else:
        form = BookForm()

    return render(request, "add_book.html", {"form": form})

@login_required(login_url='login')
def edit_book(request, id):
    book = Book.objects.get(id=id)

    if request.user != book.owner:
        return redirect('home')

    form = BookForm(
        request.POST or None,
        request.FILES or None,
        instance=book
    )

    if form.is_valid():
        book = form.save(commit=False)

        if request.POST.get('clear_image'):
            book.image.delete(save=False)
            book.image = None

        book.save()
        return redirect('home')

    return render(request, 'add_book.html', {'form': form})
@login_required(login_url='login')
def search_books(request):
    query = request.GET.get('q')

    results = []

    if query:
        results = Book.objects.filter(
            Q(title__icontains=query) |
            Q(author__icontains=query)
        )

    return render(request, 'search_results.html', {
        'query': query,
        'results': results
    })
@login_required(login_url='login')
def delete_book(request, id):
    book = Book.objects.get(id=id)

    if request.user != book.owner:
        return redirect('home')

    book.delete()
    return redirect('home')
def register(request):

    if request.method == "POST":
        username = request.POST["username"]
        email = request.POST["email"]
        password1 = request.POST["password1"]
        password2 = request.POST["password2"]

        if password1 != password2:
            messages.error(request, "Passwords do not match.")
            return redirect("register")

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists.")
            return redirect("register")

        User.objects.create_user(
            username=username,
            email=email,
            password=password1
        )

        messages.success(request, "Account created successfully.")
        return redirect("login")

    return render(request, "register.html")

def login_user(request):

    if request.method == "POST":

        username = request.POST["username"]
        password = request.POST["password"]

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            login(request, user)
            return redirect("home")

        messages.error(request, "Invalid username or password.")

    return render(request, "login.html")

def logout_user(request):
    logout(request)
    return redirect("login")

def chatbot(request):
    return render(request, "aichatbot.html")
@csrf_exempt
def chat_with_qwen(request):

    if request.method == "POST":

        data = json.loads(request.body)

        prompt = data.get("message")

        url = "http://localhost:11434/api/generate"

        payload = {
            "model": "qwen2.5:3b",
            "prompt": prompt,
            "stream": False
        }

        response = requests.post(url, json=payload)

        result = response.json()

        return JsonResponse({
            "response": result["response"]
        })

    return JsonResponse({"error":"POST request required"})



    
    




# Create your views here.
