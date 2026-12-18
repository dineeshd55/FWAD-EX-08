EX-08 Student Slot Schedule using Bootstrap

AIM:

Design a responsive, visually appealing student slot Timetable/Schedule using Bootstrap.

DESIGN STEPS:

Step 1:
Clone the repository from GitHub.

Step 2:
Create a Django project.

Step 3:
Create a New App under the Django project.

Step 4:
Add the Bootstrap CDN link inside the <head> section.

Step 5:
Insert a table element with Bootstrap table classes.

Step 6:
Construct the complete table.

Step 7:
Add a header/footer displaying copyright information.

Step 8:
Publish the website on localhost.

PROGRAM :

**`myproj/urls.py`**
```python
from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('schedule.urls')),
]
```

**`schedule/urls.py`**
```python
from django.urls import path
from . import views

urlpatterns = [
    path('', views.schedule_view, name='schedule'),
]
```

**`schedule/views.py`**
```python
from django.shortcuts import render


def schedule_view(request):
    return render(request, 'schedule/schedule.html')
```

**`schedule/templates/schedule/schedule.html`**
```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Student Slot Schedule</title>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css" rel="stylesheet">
</head>
<body class="bg-light d-flex flex-column min-vh-100">

    <header class="bg-primary text-white text-center py-4 shadow-sm">
        <div class="container">
            <h1 class="h3 mb-1">Weekly Student Slot Schedule</h1>
            <p class="mb-0">DINEESH A &mdash; Academic Timetable</p>
        </div>
    </header>

    <main class="container my-4 flex-grow-1">
        <div class="card shadow-sm border-0">
            <div class="card-body">
                <h2 class="h5 text-center text-secondary mb-3">Slot Timetable (Monday &ndash; Saturday)</h2>

                <div class="table-responsive">
                    <table class="table table-bordered table-hover text-center align-middle mb-0">
                        <thead class="table-dark">
                            <tr>
                                <th>Time</th>
                                <th>Monday</th>
                                <th>Tuesday</th>
                                <th>Wednesday</th>
                                <th>Thursday</th>
                                <th>Friday</th>
                                <th>Saturday</th>
                            </tr>
                        </thead>
                        <tbody>
                            <tr>
                                <th class="table-secondary">8:00 - 9:45 AM</th>
                                <td class="table-primary">Computer Architecture</td>
                                <td class="table-info">Web Development</td>
                                <td class="table-light text-muted">Free</td>
                                <td class="table-success">Communicative English</td>
                                <td class="table-success">Communicative English</td>
                                <td class="table-warning">Python Programming</td>
                            </tr>
                            <tr>
                                <th class="table-secondary">9:45 - 11:15 AM</th>
                                <td class="table-light text-muted">Free</td>
                                <td class="table-danger">Calculus Maths</td>
                                <td class="table-light text-muted">Free</td>
                                <td class="table-warning">Python Programming</td>
                                <td class="table-light text-muted">Free</td>
                                <td class="table-primary">Computer Architecture</td>
                            </tr>
                            <tr>
                                <th class="table-secondary">12:15 - 1:15 PM</th>
                                <td class="table-secondary">11:30 AM - 12:15 PM (Mentor Meeting)</td>
                                <td class="table-secondary">Mentor Meeting</td>
                                <td class="table-secondary">Mentor Meeting</td>
                                <td class="table-secondary">Mentor Meeting</td>
                                <td class="table-light text-muted">Free</td>
                                <td class="table-secondary">Mentor Meeting</td>
                            </tr>
                            <tr>
                                <th class="table-secondary">1:15 - 2:45 PM</th>
                                <td class="table-light text-muted">Free</td>
                                <td class="table-danger">Calculus Maths</td>
                                <td class="table-light text-muted">Free</td>
                                <td class="table-info">Web Development</td>
                                <td class="table-light text-muted">Free</td>
                                <td class="table-primary">Digital Electronics</td>
                            </tr>
                            <tr>
                                <th class="table-secondary">3:00 - 4:30 PM</th>
                                <td class="table-light text-muted">Free</td>
                                <td class="table-light text-muted">Free</td>
                                <td class="table-warning">Python Programming</td>
                                <td class="table-primary">Digital Electronics</td>
                                <td class="table-info">Web Development</td>
                                <td class="table-light text-muted">Free</td>
                            </tr>
                        </tbody>
                    </table>
                </div>
            </div>
        </div>
    </main>

    <footer class="bg-dark text-white text-center py-3 mt-auto">
        <div class="container">
            <small>&copy; 2026 DINEESH A. All Rights Reserved.</small>
        </div>
    </footer>

    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/js/bootstrap.bundle.min.js"></script>
</body>
</html>
```

OUTPUT:

![Student Slot Schedule Output](output.png)

RESULT:
A responsive, visually appealing student slot Timetable/Schedule web page using Bootstrap was designed successfully.
