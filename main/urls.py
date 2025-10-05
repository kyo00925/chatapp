from django.urls import path
from . import views
urlpatterns = [
    path("",views.index,name = "index"),
    path("signup",views.signup,name = "signup"),
    path("login/", views.LoginView.as_view(), name="login"),
    path("friends/", views.FriedsView.as_view(), name="friends"),
    path("settings/", views.SettingsView.as_view(), name="settings"),
    path("talk_room/<user_id>", views.talk_room, name="talk_room"),
    path("username_change/", views.UserNameChangeView.as_view(),name="username_change"),
    path("username_change_done/", views.UsarnameChangeDoneView.as_view(), name="username_change_done"),
    path("email_change/", views.EmailChangeView.as_view(), name="email_change"),
    path("email_change_done/", views.email_change_done, name="email_change_done"),
    path("icon_change/",views.icon_change,name="icon_change"),
    path("icon_change_done/",views.icon_change_done,name="icon_change_done"),
]