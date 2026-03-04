from django.urls import path

from .views import process_get_view, user_form, handle_file_upload, handle_file_upload_limit

app_name="requestdataapp"

urlpatterns = [
    path("get/", process_get_view,name="get-view"),
    path("bio/", user_form, name ="user_form"),
    path("upload/", handle_file_upload, name ="file-upload"),
    path("upload_limit/", handle_file_upload_limit, name ="file-upload-limit"),

]

