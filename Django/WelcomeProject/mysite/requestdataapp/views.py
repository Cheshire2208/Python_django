from django.core.files.storage import FileSystemStorage
from django.http import HttpRequest, HttpResponse
from django.shortcuts import render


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
    return render(request, "requestdataapp/user-bio-form.html")

def handle_file_upload(request: HttpRequest)-> HttpResponse:
    if request.method == "POST" and request.FILES.get("myfile"):
        myfile = request.FILES["myfile"]
        fs = FileSystemStorage()
        filename = fs.save(myfile.name, myfile)
        print("Saved file", filename)
    return render(request, "requestdataapp/file-upload.html")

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
