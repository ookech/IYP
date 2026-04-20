from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login
from django.contrib import messages
from django.http import HttpResponse
from django.db.models import Q
from .models import Profile, Opportunity, Connection, Post, Comment
from .forms import ProfileForm, OpportunityForm, PostForm, CommentForm

def home(request):
    posts = Post.objects.all().order_by('-date_posted')[:10]
    opportunities = Opportunity.objects.all().order_by('-date_posted')[:5]

    # Get statistics for the homepage
    alumni_count = Profile.objects.count()
    opportunities_count = Opportunity.objects.count()
    posts_count = Post.objects.count()
    connections_count = Connection.objects.count()

    context = {
        'posts': posts,
        'opportunities': opportunities,
        'alumni_count': alumni_count,
        'opportunities_count': opportunities_count,
        'posts_count': posts_count,
        'connections_count': connections_count,
    }

    return render(request, 'ifyapp/home.html', context)

def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password1')
            user = authenticate(request, username=username, password=password)
            if user is not None:
                login(request, user)
            messages.success(request, f'Welcome, {username}! Let\'s complete your profile.')
            return redirect('onboarding')
    else:
        form = UserCreationForm()
    return render(request, 'ifyapp/register.html', {'form': form})

@login_required
def onboarding(request):
    profile, created = Profile.objects.get_or_create(user=request.user)
    if request.method == 'POST':
        form = ProfileForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            messages.success(request, 'Your profile is ready. Welcome to the network!')
            return redirect('profile_detail', pk=profile.pk)
    else:
        form = ProfileForm(instance=profile)
    return render(request, 'ifyapp/onboarding.html', {'form': form})

@login_required
def profile_list(request):
    query = request.GET.get('q')
    profiles = Profile.objects.all()
    if query:
        profiles = profiles.filter(
            Q(user__username__icontains=query) |
            Q(cohort__icontains=query) |
            Q(skills__icontains=query) |
            Q(location__icontains=query)
        )
    return render(request, 'ifyapp/profile_list.html', {'profiles': profiles, 'query': query})

@login_required
def profile_detail(request, pk):
    profile = get_object_or_404(Profile, pk=pk)
    return render(request, 'ifyapp/profile_detail.html', {'profile': profile})

@login_required
def edit_profile(request):
    profile, created = Profile.objects.get_or_create(user=request.user)
    if request.method == 'POST':
        form = ProfileForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            return redirect('profile_detail', pk=profile.pk)
    else:
        form = ProfileForm(instance=profile)
    return render(request, 'ifyapp/edit_profile.html', {'form': form})

@login_required
def opportunities(request):
    opportunities = Opportunity.objects.all().order_by('-date_posted')
    return render(request, 'ifyapp/opportunities.html', {'opportunities': opportunities})

@login_required
def add_opportunity(request):
    if request.method == 'POST':
        form = OpportunityForm(request.POST)
        if form.is_valid():
            opportunity = form.save(commit=False)
            opportunity.posted_by = request.user
            opportunity.save()
            return redirect('opportunities')
    else:
        form = OpportunityForm()
    return render(request, 'ifyapp/add_opportunity.html', {'form': form})

@login_required
def send_connection_request(request, pk):
    to_user = get_object_or_404(User, pk=pk)
    if request.user != to_user:
        Connection.objects.get_or_create(from_user=request.user, to_user=to_user)
    return redirect('profile_detail', pk=pk)

@login_required
def connections(request):
    sent = Connection.objects.filter(from_user=request.user)
    received = Connection.objects.filter(to_user=request.user)
    return render(request, 'ifyapp/connections.html', {'sent': sent, 'received': received})

@login_required
def accept_connection(request, pk):
    connection = get_object_or_404(Connection, pk=pk, to_user=request.user)
    connection.status = 'accepted'
    connection.save()
    return redirect('connections')

@login_required
def posts(request):
    posts = Post.objects.all().order_by('-date_posted')
    if request.method == 'POST':
        form = PostForm(request.POST)
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            post.save()
            return redirect('posts')
    else:
        form = PostForm()
    return render(request, 'ifyapp/posts.html', {'posts': posts, 'form': form})

@login_required
def like_post(request, pk):
    post = get_object_or_404(Post, pk=pk)
    if request.user in post.likes.all():
        post.likes.remove(request.user)
    else:
        post.likes.add(request.user)
    return redirect('posts')

@login_required
def add_comment(request, pk):
    post = get_object_or_404(Post, pk=pk)
    if request.method == 'POST':
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.post = post
            comment.author = request.user
            comment.save()
            return redirect('posts')
    else:
        form = CommentForm()
    return render(request, 'ifyapp/add_comment.html', {'form': form, 'post': post})
