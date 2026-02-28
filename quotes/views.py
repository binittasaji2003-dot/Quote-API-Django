import requests
import urllib3
from django.shortcuts import render

# Disable SSL warning (for demo purpose only)
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

def quote_view(request):
    try:
        response = requests.get(
            "https://api.quotable.io/random",
            verify=False   # VERY IMPORTANT
        )
        data = response.json()

        quote = data.get('content', "No quote available")
        author = data.get('author', "Unknown")

    except Exception as e:
        quote = "API Error Occurred"
        author = "Check Connection"

    return render(request, 'quote.html', {
        'quote': quote,
        'author': author
    })