from django.shortcuts import render
from django.http import JsonResponse

# In-memory data (no database needed)
TEAM_MEMBERS = [
    {"name": "Alice Johnson", "role": "Backend Developer", "emoji": "👩‍💻"},
    {"name": "Bob Smith",    "role": "Frontend Developer", "emoji": "👨‍🎨"},
    {"name": "Carol White",  "role": "DevOps Engineer",    "emoji": "👩‍🔧"},
]

FEATURES = [
    {"title": "Fast",    "desc": "Built with performance in mind.",  "icon": "⚡"},
    {"title": "Simple",  "desc": "Clean, readable Django code.",     "icon": "✨"},
    {"title": "No DB",   "desc": "Zero database configuration.",     "icon": "🚀"},
]


def home(request):
    context = {
        "title": "Welcome",
        "features": FEATURES,
    }
    return render(request, "myapp/home.html", context)


def about(request):
    context = {
        "title": "About Us",
        "team": TEAM_MEMBERS,
    }
    return render(request, "myapp/about.html", context)


def contact(request):
    message = None
    if request.method == "POST":
        name = request.POST.get("name", "").strip()
        email = request.POST.get("email", "").strip()
        body = request.POST.get("message", "").strip()
        if name and email and body:
            # No DB — just acknowledge receipt
            message = f"Thanks {name}! We'll reach you at {email}."
        else:
            message = "Please fill in all fields."
    return render(request, "myapp/contact.html", {"title": "Contact", "message": message})


def api_team(request):
    """Simple JSON API endpoint — no database."""
    return JsonResponse({"team": TEAM_MEMBERS})
