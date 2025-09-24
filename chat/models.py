from django.db import models
from django.contrib.auth.models import User
from django.utils.text import slugify
from django.contrib.auth.hashers import make_password, check_password


class Room(models.Model):
    name = models.CharField(max_length=80, unique=True)
    slug = models.SlugField(max_length=100, unique=True, blank=True)
    members = models.ManyToManyField(User, related_name="rooms", blank=True)
    password_hash = models.CharField(max_length=128, blank=True)


    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)


    # API ساده برای ست/چک پسورد
    def set_password(self, raw_password: str):
        self.password_hash = make_password(raw_password)


    def check_password(self, raw_password: str) -> bool:
        return check_password(raw_password, self.password_hash)


    def __str__(self):
        return self.name


class Message(models.Model):
    room = models.ForeignKey(Room, on_delete=models.CASCADE, related_name="messages")
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    content = models.TextField(max_length=2000)
    created = models.DateTimeField(auto_now_add=True)


    class Meta:
        ordering = ["created"]


    def __str__(self):
        return f"{self.user} @ {self.room}: {self.content[:30]}"