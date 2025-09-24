from django.urls import path
from . import views


urlpatterns = [
path("", views.room_list, name="room_list"),
path("rooms/create/", views.create_room, name="create_room"),
path("rooms/<slug:slug>/", views.room_detail, name="room_detail"),
path("rooms/<slug:slug>/join/", views.room_join, name="room_join"),
path("rooms/<slug:slug>/send/", views.send_message, name="send_message"),
path("rooms/<slug:slug>/messages/", views.messages_partial, name="messages_partial"),
]