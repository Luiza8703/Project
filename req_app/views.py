import requests
from django.http import HttpResponse
from django.shortcuts import render

def home(request):
    html = """
    <!DOCTYPE html>
    <html lang="ru">
    <head>
        <meta charset="UTF-8">
        <title>Мой Django-проект</title>
    </head>
    <body>
        <h1 style="color: blue;">
            Вас приветствует новый проект
        </h1>
    </body>
    </html>
    """
    return HttpResponse(html)


def api_data(request):
    url = "https://api.saidbamu.beget.tech/api/submitData/2/"

    try:
        response = requests.get(url, timeout=15)

        result = response.text

        return HttpResponse(
            f"<h2>Ответ API:</h2><pre>{result}</pre>"
        )

    except requests.RequestException as error:
        return HttpResponse(
            f"Ошибка обращения к API: {error}",
            status=502
        )


def style_page(request):
    return render(request, 'style.html')