from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import HttpResponseForbidden
from .models import Room, Message
from .forms import RoomForm, RoomJoinForm, MessageForm, SignupForm
from django.views.decorators.http import require_POST
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login as auth_login



@login_required
def room_list(request):
    rooms = Room.objects.all()
    form = RoomForm()
    join_form = RoomJoinForm()
    return render(request, "chat/room_list.html", {"rooms": rooms, "form": form, "join_form": join_form})


@login_required
def create_room(request):
    if request.method == "POST":
        form = RoomForm(request.POST)
        if form.is_valid():
            room = form.save()
            room.members.add(request.user) # سازنده عضو می‌شود
            return redirect("room_detail", slug=room.slug)
    return redirect("room_list")


@login_required
def room_detail(request, slug):
    room = get_object_or_404(Room, slug=slug)
    if request.user not in room.members.all():
        return redirect("room_join", slug=room.slug)
    form = MessageForm()
    return render(request, "chat/room_detail.html", {"room": room, "form": form})


@login_required
def room_join(request, slug):
    room = get_object_or_404(Room, slug=slug)
    if request.method == "POST":
        form = RoomJoinForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data["username"].strip()
            password = form.cleaned_data["password"]
            if username == room.name and room.check_password(password):
                room.members.add(request.user)
                messages.success(request, "با موفقیت وارد گروه شدی!")
                return redirect("room_detail", slug=room.slug)
            messages.error(request, "نام گروه یا پسورد اشتباه است.")
    else:
        form = RoomJoinForm(initial={"username": room.name})
    return render(request, "chat/join.html", {"room": room, "form": form})


@login_required
@require_POST
def send_message(request, slug):
    room = get_object_or_404(Room, slug=slug)
    if request.user not in room.members.all():
        return HttpResponseForbidden("عضویت لازم است")
    form = MessageForm(request.POST)
    if form.is_valid():
        Message.objects.create(room=room, user=request.user, content=form.cleaned_data["content"])
    return messages_partial(request, slug)


@login_required
def messages_partial(request, slug):
    room = get_object_or_404(Room, slug=slug)
    if request.user not in room.members.all():
        return HttpResponseForbidden("عضویت لازم است")
    return render(request, "chat/_messages.html", {"room": room})


# Auth: signup ساده
def signup_view(request):
    if request.method == "POST":
        form = SignupForm(request.POST)
        if form.is_valid():
            user = form.save()
            auth_login(request, user)
            return redirect("room_list")
    else:
        form = SignupForm()
    return render(request, "chat/signup.html", {"form": form})