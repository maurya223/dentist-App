from django.shortcuts import render, redirect
from .models import Blog
from django.contrib.auth.decorators import login_required

@login_required
def create_blog(request):
    if request.user.user_type != "doctor":
        return redirect("patient_dashboard")

    if request.method == "POST":
        title = request.POST['title']
        category = request.POST['category']
        summary = request.POST['summary']
        content = request.POST['content']
        image = request.FILES.get('image')
        is_draft = "is_draft" in request.POST

        Blog.objects.create(
            author=request.user,
            title=title,
            category=category,
            summary=summary,
            content=content,
            image=image,
            is_draft=is_draft
        )
        return redirect("doctor_dashboard")
    return render(request, "blog/create_blog.html")

@login_required
def view_blogs(request):
    blogs = Blog.objects.filter(is_draft=False)
    return render(request, "blog/view_blogs.html", {"blogs": blogs})
