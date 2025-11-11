import random
import string
from django.shortcuts import render

def home(request):
    password = ''
    if request.method == 'POST':
        length = int(request.POST.get('length', 12))
        use_letters = 'letters' in request.POST
        use_digits = 'digits' in request.POST
        use_symbols = 'symbols' in request.POST

        characters = ''
        if use_letters:
            characters += string.ascii_letters
        if use_digits:
            characters += string.digits
        if use_symbols:
            characters += string.punctuation

        if characters:
            password = ''.join(random.choice(characters) for _ in range(length))

    return render(request, 'generator/home.html', {'password': password})
