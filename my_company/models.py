from django.db import models


class Department(models.Model):
    name = models.CharField(max_length=80)
    code = models.CharField(max_length=20, unique=True)
    headcount_target = models.PositiveIntegerField(default=10)
    is_active = models.BooleanField(default=True)

    def __str__(self) -> str:
        return f"{self.name} ({self.code})"


class Employee(models.Model):
    GROUP_CHOICES = [
        ("exec", "Executive"),
        ("division", "Division"),
    ]

    full_name = models.CharField(max_length=50)
    role = models.CharField(max_length=80)
    bio = models.TextField()
    group = models.CharField(max_length=20, choices=GROUP_CHOICES, default="division")
    department = models.ForeignKey(
        Department,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="employees",
    )

    @property
    def name(self):
        return self.full_name

    @property
    def description(self):
        return self.bio

    @property
    def is_exec(self):
        return self.group == "exec"

    def __str__(self) -> str:
        return f"{self.full_name} — {self.role}"


class NewsArticle(models.Model):
    title = models.CharField(max_length=120)
    category = models.CharField(max_length=50)
    summary = models.TextField()
    published_at = models.DateField()
    pic_link = models.URLField(blank=True, default='')
    image = models.ImageField(upload_to="news/", blank=True, null=True)
    is_featured = models.BooleanField(default=False)

    def __str__(self) -> str:
        return self.title

class OfficeBranch(models.Model):
    country_code = models.CharField(max_length=3)
    city = models.CharField(max_length=50)
    address = models.CharField(max_length=50)
    phone = models.CharField(max_length=15)
    is_open = models.BooleanField(default=True)

    def __str__(self) -> str:
        return f"{self.city} ({self.country_code})"


class ContactMessage(models.Model):
    sender_name = models.CharField(max_length=50)
    email = models.EmailField()
    subject = models.CharField(max_length=160)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self) -> str:
        return f"{self.subject} — {self.sender_name}"