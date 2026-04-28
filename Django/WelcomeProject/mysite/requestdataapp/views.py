from django.core.files.storage import FileSystemStorage
from django.http import HttpRequest, HttpResponse, HttpResponseRedirect
from django.shortcuts import render, redirect

from .forms import UserBioForm, UploadFileForm


def process_get_view(request: HttpRequest) -> HttpResponse:
    a = request.GET.get("a", "")
    b = request.GET.get("b","")
    result = a + b
    context = {
        "result" : result,
        "a": a,
        "b": b,
    }
    return render(request, "requestdataapp/request-query-params.html", context=context)

def user_form(request: HttpRequest)-> HttpResponse:
    if request.method == "POST":
        form = UserBioForm(request.POST)
        form = UserBioForm()
    else:
        form = UserBioForm()
    context = {
        "form": form,
    }
    return render(request, "requestdataapp/user-bio-form.html", context=context)

def handle_file_upload(request: HttpRequest)-> HttpResponse:

    if request.method == "POST":
        form = UploadFileForm(request.POST, request.FILES)
        if form.is_valid():
            # myfile = request.FILES["myfile"]
            myfile = form.cleaned_data["file"]
            fs = FileSystemStorage()
            filename = fs.save(myfile.name, myfile)
            print("Saved file", filename)
    else:
        form=UploadFileForm
    context = {
        "form": form
    }
    return render(request, "requestdataapp/file-upload.html", context=context)

def handle_file_upload_limit(request: HttpRequest)-> HttpResponse:
    success_message = None

    if request.method == "POST" and request.FILES.get("myfile"):
        myfile = request.FILES["myfile"]
        if myfile.size > 0.1*1024*1024:
            error_message = "Размер файла не должен превышать 0.1 Мб"
            print('🔥 file size is more than 0.1 MB:', round(myfile.size/1024/1024,2),"MB")
        else:
            success_message = "Файл успешно сохранён"
            fs = FileSystemStorage()
            filename = fs.save(myfile.name, myfile)
            print("Saved file", filename)
            error_message = None
        context = {
                "error_message": error_message,
                "success_message": success_message
            }
    return render(request, "requestdataapp/file-upload-limit.html", context=context)
