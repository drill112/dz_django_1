import random
from django.shortcuts import render

def home(request):
    predictions = [
        "Сегодня тебя ждет удача",
        "Будет хороший день",
        "Скоро будет приятная новость",
        "Сегодня лучше довериться интуиции",
        "Тебя ждет что-то интересное",
    ]

    prediction = random.choice(predictions)
    return render(request, 'home.html', {'prediction': prediction})