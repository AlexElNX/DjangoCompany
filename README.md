# Vanguard Systems (Django)

A web application built with **Django** and **SQLite** featuring user authentication, role-based admin access, news filtering with pagination, and management tools for departments, employees, news articles, and office branches[cite: 3, 4].

## Features
- **Authentication & Access Control**: Registration (`login`, `email`, `password` + confirmation), login, logout, protected pages, and an `Admin` section restricted to `admin` / `admin123`
- **News Feed & Pagination**: Category filtering and `Paginator` (`10` items per page) on the News page[cite: 4].
- **Admin Panel**: Create, update, and delete departments, employees, news articles, and office branches[cite: 3].

## Screenshots

![News Page](screenshots/1.png)
![News Page](screenshots/2.png)
![News Page](screenshots/3.png)
![News Page](screenshots/4.png)
![News Page](screenshots/5.png)
![News Page](screenshots/6.png)
![Admin Page](screenshots/7.png)
![Admin Page](screenshots/8.png)
![Admin Page](screenshots/9.png)
![Admin Page](screenshots/10.png)
---

## Tech Stack
- **Backend**: Django
- **Database**: SQLite
- **ORM**: Django ORM
- **Frontend**: Django Templates, Bootstrap 5[cite: 3, 4]