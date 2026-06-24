from django.shortcuts import render, redirect
from django.http import StreamingHttpResponse, JsonResponse
from django.contrib.auth import authenticate, login, logout, update_session_auth_hash
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required

from .ml_model import predict_activity
from .camera import generate_frames, current_action   
import predictor.camera as cam   

def get_action(request):
    return JsonResponse({'action': current_action})   



def home(request):
    return render(request, 'index.html')


def login_view(request):
    if request.method == "POST":
        user = authenticate(
            request,
            username=request.POST.get('username'),
            password=request.POST.get('password')
        )
        if user:
            login(request, user)
            return redirect('predict')
        else:
            return render(request, 'index.html', {'error': 'Invalid Login ❌'})
    return redirect('home')


def register_view(request):
    if request.method == "POST":
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')

        if User.objects.filter(username=username).exists():
            return render(request, 'index.html', {'error': 'Username already exists ❌'})

        User.objects.create_user(username=username, email=email, password=password)
        return redirect('home')

    return redirect('home')


def about(request):
    return render(request, 'about.html')


@login_required
def predict(request):
    result = None
    confidence = 85

    if request.method == "POST":
        try:
            values = [
                float(request.POST.get('time')),
                float(request.POST.get('t')),
                float(request.POST.get('lounge')),
                float(request.POST.get('upstairs')),
                float(request.POST.get('study')),
            ]

            result = predict_activity(values)

        except:
            result = "Invalid Input ❌"

    return render(request, 'predict.html', {
        'result': result,
        'confidence': confidence
    })


@login_required
def profile(request):
    user = request.user
    message = None

    if request.method == "POST":

        if "update_profile" in request.POST:
            user.username = request.POST.get("username")
            user.email = request.POST.get("email")
            user.save()
            message = "Profile Updated ✅"

        if "change_password" in request.POST:
            old = request.POST.get("old_password")
            new = request.POST.get("new_password")

            if user.check_password(old):
                user.set_password(new)
                user.save()
                update_session_auth_hash(request, user)
                message = "Password Changed ✅"
            else:
                message = "Wrong Old Password ❌"

    return render(request, 'profile.html', {'message': message})


def logout_view(request):
    logout(request)
    return redirect('home')


@login_required
def camera_view(request):
    return render(request, 'camera.html')


@login_required
def camera_stream(request):
    return StreamingHttpResponse(
        generate_frames(),
        content_type='multipart/x-mixed-replace; boundary=frame'
    )


def camera_feed(request):
    return StreamingHttpResponse(generate_frames(),
        content_type='multipart/x-mixed-replace; boundary=frame')