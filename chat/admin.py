from django.contrib import admin
from django import forms
from django.forms import PasswordInput
from .models import Room, Message


# فرم اختصاصی برای Room تا پسوردِ گروه را به‌صورت امن ست کنیم
class RoomAdminForm(forms.ModelForm):
# فیلد پسورد اختیاری؛ اگر پر شود، هش آن ذخیره می‌شود
    password = forms.CharField(
        label="پسورد جدید گروه",
        widget=PasswordInput(render_value=False),
        required=False,
        help_text=(
        "در صورت پر کردن، پسورد گروه عوض می‌شود. خالی بگذار تا تغییری نکند."
        ),
        )


    class Meta:
        model = Room
        fields = ["name", "members", "password"] # slug و password_hash را خودکار مدیریت می‌کنیم


    def save(self, commit=True):
        room = super().save(commit=False)
        pwd = self.cleaned_data.get("password")
        if pwd:
            room.set_password(pwd)
        if commit:
            room.save()
            self.save_m2m()
        return room


class MessageInline(admin.TabularInline):
    model = Message
    extra = 0
    can_delete = True
    readonly_fields = ("user", "content", "created")
    fields = ("user", "content", "created")


@admin.register(Room)
class RoomAdmin(admin.ModelAdmin):
    form = RoomAdminForm
    list_display = ("name", "slug", "member_count")
    search_fields = ("name",)
    prepopulated_fields = {"slug": ("name",)} # اختیاری؛ مدل نیز خودش اسلاگ را می‌سازد
    filter_horizontal = ("members",)
    readonly_fields = () # می‌تونی اینجا "password_hash" را هم readonly نشان بدهی اگر خواستی
    inlines = [MessageInline]


    def member_count(self, obj):
        return obj.members.count()
    member_count.short_description = "تعداد اعضا"


@admin.register(Message)
class MessageAdmin(admin.ModelAdmin):
    list_display = ("room", "user", "short_content", "created")
    list_filter = ("room", "user", "created")
    search_fields = ("content", "user__username", "room__name")


    def short_content(self, obj):
        return (obj.content[:50] + "…") if len(obj.content) > 50 else obj.content
    short_content.short_description = "متن"