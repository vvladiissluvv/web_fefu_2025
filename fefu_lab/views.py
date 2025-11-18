from django.http import HttpResponse, Http404
from django.shortcuts import render
from django.views import View

def home_page(request):
    return render(request, 'fefu_lab/home.html')

def about_page(request):
    return render(request, 'fefu_lab/about.html')

def student_profile(request, student_id):
    students = {
        1: {"name": "Иван Иванов", "group": "Б9120-01.03.02", "faculty": "Цифровых технологий"},
        2: {"name": "Петр Петров", "group": "Б9121-01.03.02", "faculty": "Информационных технологий"},
        3: {"name": "Мария Сидорова", "group": "Б9122-01.03.03", "faculty": "Программной инженерии"}
    }
    
    student = students.get(student_id)
    if not student:
        raise Http404("Студент с таким ID не найден")
    
    context = {
        'student_id': student_id,
        'student_name': student['name'],
        'student_group': student['group'],
        'student_faculty': student['faculty']
    }
    return render(request, 'fefu_lab/student_profile.html', context)

class CourseDetailView(View):
    def get(self, request, course_slug):
        courses = {
            'python-basic': {
                'title': 'Основы программирования на Python',
                'description': 'Базовый курс по программированию на языке Python',
                'duration': '36 часов',
                'instructor': 'Доцент Сидоров А.В.'
            },
            'web-development': {
                'title': 'Веб-разработка на Django',
                'description': 'Создание веб-приложений с использованием фреймворка Django',
                'duration': '48 часов',
                'instructor': 'Профессор Иванова М.К.'
            },
            'data-science': {
                'title': 'Введение в Data Science',
                'description': 'Основы анализа данных и машинного обучения',
                'duration': '42 часа',
                'instructor': 'Профессор Петров С.Н.'
            }
        }
        
        course = courses.get(course_slug)
        if not course:
            raise Http404("Курс не найден")
        
        context = {
            'course_slug': course_slug,
            'course_title': course['title'],
            'course_description': course['description'],
            'course_duration': course['duration'],
            'course_instructor': course['instructor']
        }
        return render(request, 'fefu_lab/course_detail.html', context)

def custom_404_view(request, exception):
    return render(request, 'fefu_lab/404.html', status=404)