from datetime import date
from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render
from django.utils.dateparse import parse_date
from .models import ContactMessage, Department, Employee, NewsArticle, OfficeBranch
def home(request, _=None):
    return render(request, "home.html")

def news(request, _=None):
    db_news = NewsArticle.objects.order_by("-published_at", "id")
    return render(request, "news.html", {"db_news": db_news})

def management(request, _=None):
    employees = list(Employee.objects.select_related("department").all())
    exec_team = [emp for emp in employees if emp.group == "exec"]
    division_team = [emp for emp in employees if emp.group != "exec"]

    context = {
        "page_meta": {
            "kicker": "Leadership & Roster",
            "subtitle": "Executive leadership, directors, and engineering specialists driving Vanguard Systems.",
        },
        "roster": {
            "all": employees,
            "exec": exec_team,
            "division": division_team,
            "sections": [
                {
                    "id": "roster-exec",
                    "title": "Executive Board & Senior Leadership",
                    "items": exec_team,
                    "is_exec_section": True,
                },
                {
                    "id": "roster-division",
                    "title": "Engineering, Product, Legal & Operations Division",
                    "items": division_team,
                    "is_exec_section": False,
                },
            ],
        },
    }
    return render(request, "management.html", context)


def admin(request, _=None):
    if request.method == "POST":
        action = request.POST.get("action")

        # Departments
        if action == "create_department":
            Department.objects.create(
                name=request.POST.get("name", "").strip(),
                code=request.POST.get("code", "").strip(),
                headcount_target=int(request.POST.get("headcount_target") or 1),
                is_active=request.POST.get("is_active") == "on",
            )
            messages.success(request, "Department created.")

        elif action == "update_department":
            dept = get_object_or_404(Department, id=request.POST.get("department_id"))
            dept.name = request.POST.get("name", "").strip()
            dept.code = request.POST.get("code", "").strip()
            dept.headcount_target = int(request.POST.get("headcount_target") or 1)
            dept.is_active = request.POST.get("is_active") == "on"
            dept.save()
            messages.success(request, f'Department "{dept.name}" updated.')

        elif action == "delete_department":
            dept = get_object_or_404(Department, id=request.POST.get("department_id"))
            name = dept.name
            dept.delete()
            messages.success(request, f'Department "{name}" deleted.')

        # Employees
        elif action == "create_employee":
            dept_id = request.POST.get("department_id")
            department = get_object_or_404(Department, id=dept_id) if dept_id else None
            Employee.objects.create(
                full_name=request.POST.get("full_name", "").strip(),
                role=request.POST.get("role", "").strip(),
                group=request.POST.get("group", "division"),
                department=department,
                bio=request.POST.get("bio", "").strip(),
            )
            messages.success(request, "Employee added.")

        elif action == "update_employee":
            emp = get_object_or_404(Employee, id=request.POST.get("employee_id"))
            dept_id = request.POST.get("department_id")
            emp.full_name = request.POST.get("full_name", "").strip()
            emp.role = request.POST.get("role", "").strip()
            emp.group = request.POST.get("group", "division")
            emp.department = get_object_or_404(Department, id=dept_id) if dept_id else None
            emp.bio = request.POST.get("bio", "").strip()
            emp.save()
            messages.success(request, f'Employee "{emp.full_name}" updated.')

        elif action == "delete_employee":
            emp = get_object_or_404(Employee, id=request.POST.get("employee_id"))
            name = emp.full_name
            emp.delete()
            messages.success(request, f'Employee "{name}" deleted.')

        # News articles
        elif action == "create_news":
            published_raw = request.POST.get("published_at")
            published_val = parse_date(published_raw) if published_raw else date.today()
            NewsArticle.objects.create(
                title=request.POST.get("title", "").strip(),
                category=request.POST.get("category", "").strip(),
                published_at=published_val or date.today(),
                pic_link=request.POST.get("image_url", "").strip(),
                is_featured=request.POST.get("is_featured") == "on",
                summary=request.POST.get("summary", "").strip(),
            )
            messages.success(request, "News article published.")

        elif action == "delete_news":
            article = get_object_or_404(NewsArticle, id=request.POST.get("news_id"))
            title = article.title
            article.delete()
            messages.success(request, f'Article "{title}" deleted.')

        # Office branches
        elif action == "create_branch":
            OfficeBranch.objects.create(
                country_code=request.POST.get("country_code", "").strip().upper(),
                city=request.POST.get("city", "").strip(),
                address=request.POST.get("address", "").strip(),
                phone=request.POST.get("phone", "").strip(),
                is_open=request.POST.get("is_open") == "on",
            )
            messages.success(request, "Office branch added.")

        elif action == "delete_branch":
            branch = get_object_or_404(OfficeBranch, id=request.POST.get("branch_id"))
            city = branch.city
            branch.delete()
            messages.success(request, f'Branch in "{city}" deleted.')

        # Contact messages
        elif action == "delete_message":
            msg = get_object_or_404(ContactMessage, id=request.POST.get("message_id"))
            msg.delete()
            messages.success(request, "Contact message deleted.")

        return redirect(request.path)

    departments = Department.objects.prefetch_related("employees").order_by("id")
    employees = Employee.objects.select_related("department").order_by("id")
    news_list = NewsArticle.objects.order_by("-published_at", "id")
    branches = OfficeBranch.objects.order_by("id")
    contact_messages = ContactMessage.objects.order_by("-created_at", "id")

    return render(
        request,
        "admin.html",
        {
            "departments": departments,
            "employees": employees,
            "news_list": news_list,
            "branches": branches,
            "contact_messages": contact_messages,
        },
    )

def about(request, _=None):
    return render(request, "about.html")

def contacts(request, _=None):
    return render(request, "contacts.html")


def contacts_us(request, _=None):
    return render(request, "contacts.html", {"country": "United States"})

def contacts_ca(request, _=None):
    return render(request, "contacts.html", {"country": "Canada"})

def contacts_au(request, _=None):
    return render(request, "contacts.html", {"country": "Australia"})


def error_404_view(request, exception):
    return render(request, "404.html")