from django.shortcuts import get_object_or_404, render, redirect
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.contrib.auth import logout, login, authenticate
from django.utils import timezone
from django.db.models import Q
from .utility import encrypt_notes, decrypt_notes, search_blogs
from .models import Blog
from django.core.cache import cache
import logging

# Security Logging And Alerting Failuers - FIX: logger = logging.getLogger('security')

# Auhtentication Failures - FIX:
# MAX_ATTEMPTS = 3
# LOCKOUT_TIME = 30  # In seconds. Short for demonstration purposes, should be longer in production.

def logoutView(request):
    logout(request)
    return redirect('/')

def loginView(request):
    if (request.method == 'POST'):
        username = request.POST.get('username')
        password = request.POST.get('password')

        # Auhtentication Failures - FIX:
        # cache_key = f"login_attempts:{username}"
        # attempts = cache.get(cache_key, 0)

        # Too many attempts
        # if attempts >= MAX_ATTEMPTS:
        #     # Security Logging And Alerting Failuers - FIX: logger.warning("Login blocked for user '%s' due to too many failed attempts", username)
        #     return render(request, 'blogs/login.html', {'error': 'Too many failed login attempts. Please try again later.'})

        user = authenticate(request, username=username, password=password)

        # Successful login
        if user is not None:
            login(request, user)
            # Auhtentication Failures - FIX: cache.delete(cache_key)
            return redirect('/')
        
        # Failed login
        # Auhtentication Failures - FIX: cache.set(cache_key, attempts + 1, timeout=LOCKOUT_TIME)
        # Security Logging And Alerting Failuers - FIX: logger.warning("Failed login attempt for user '%s'", username)
        return render(request, 'blogs/login.html', {'error': 'Invalid username or password'})
        
    return render(request, 'blogs/login.html')

def registerView(request):
    if (request.method == 'POST'):
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = User.objects.create_user(username=username, password=password)
        user.save()
        return redirect('/')
    return render(request, 'blogs/register.html')

@login_required
def homePageView(request):
    public_blog_list = Blog.objects.filter(is_private=False).order_by('-pub_date')[:5]
    if (request.method == 'GET' and 'search' in request.GET and request.GET.get('search')):
        public_blog_list = search_blogs(request.GET.get('search'))
    own_blog_list = Blog.objects.filter(owner=request.user).order_by('-pub_date')
    return render(request, 'blogs/home.html', {'public_blog_list': public_blog_list, 'own_blog_list': own_blog_list})

@login_required
def postDetailView(request, post_id):
    blog = get_object_or_404(Blog, pk=post_id)
    # Broken Access Control - FIX: blog = get_object_or_404(Blog.objects.filter(Q(is_private=False) | Q(owner=request.user)), pk=post_id)
    return render(request, 'blogs/post_detail.html', {'blog': blog})

@login_required
def postEditView(request, post_id=None):

    # New blog post:
    if post_id is None:
        if request.method == 'POST':
            blog = Blog(
                title = request.POST.get('title'),
                owner = request.user,
                pub_date = timezone.now(),
                content = request.POST.get('content'),
                notes = request.POST.get('notes'),
                # Cryptographic Failures - FIX: notes = encrypt_notes(request.POST.get('notes')),
                is_private = request.POST.get('is_private') == 'on')
            blog.save()
            return redirect('blogs:postdetail', post_id=blog.id)
        return render(request, 'blogs/post_edit.html', {'blog': None})

    # Edit existing blog post:
    blog = get_object_or_404(Blog, pk=post_id)
    # Broken Access Control - FIX: blog = get_object_or_404(Blog, pk=post_id, owner=request.user)
    if request.method == 'POST':
        blog.title = request.POST.get('title')
        blog.content = request.POST.get('content')
        blog.notes = request.POST.get('notes')
        # Cryptographic Failures - FIX: blog.notes = encrypt_notes(request.POST.get('notes'))
        blog.is_private = request.POST.get('is_private') == 'on'
        blog.save()
        return redirect('blogs:postdetail', post_id=blog.id)
    # Cryptographic Failures - FIX: blog.notes = decrypt_notes(blog.notes)
    return render(request, 'blogs/post_edit.html', {'blog': blog})