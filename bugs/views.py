from django.shortcuts import render, redirect, get_object_or_404
from .models import Bug

# -----------------------------
# 🔹 LIST ALL BUGS
# -----------------------------
def bug_list(request):
    bugs = Bug.objects.all()
    return render(request, "bugs/bug_list.html", {"bugs": bugs})


# -----------------------------
# 🔹 CREATE NEW BUG
# -----------------------------
def bug_create(request):

    if request.method == "POST":
        title = request.POST.get("title")
        description = request.POST.get("description")
        priority = request.POST.get("priority")
        assigned_to = request.POST.get("assigned_to")

        Bug.objects.create(
            title=title,
            description=description,
            priority=priority,
            assigned_to=assigned_to
        )

        return redirect("bug_list")

    return render(request, "bugs/bug_create.html")


# -----------------------------
# 🔹 UPDATE BUG
# -----------------------------
def bug_update(request, id):
    bug = get_object_or_404(Bug, id=id)

    if request.method == "POST":
        bug.title = request.POST.get("title")
        bug.description = request.POST.get("description")
        bug.priority = request.POST.get("priority")
        bug.assigned_to = request.POST.get("assigned_to")
        bug.save()

        return redirect("bug_list")

    return render(request, "bugs/bug_update.html", {"bug": bug})


# -----------------------------
# 🔹 DELETE BUG
# -----------------------------
def bug_delete(request, id):
    bug = get_object_or_404(Bug, id=id)
    bug.delete()
    return redirect("bug_list")