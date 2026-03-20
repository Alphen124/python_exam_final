from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Student


def index(request):
    return redirect('display')


def display(request):
    students = Student.objects.all()
    return render(request, 'myapp/display.html', {'students': students})


def about(request):
    return render(request, 'myapp/about.html')


def form(request):
    if request.method == 'POST':
        stdid = request.POST.get('stdid', '').strip()
        name = request.POST.get('name', '').strip()
        score = request.POST.get('score', '').strip()

        errors = {}
        if not stdid:
            errors['stdid'] = 'กรุณากรอกรหัสนักศึกษา'
        if not name:
            errors['name'] = 'กรุณากรอกชื่อ-นามสกุล'
        if not score:
            errors['score'] = 'กรุณากรอกคะแนน'
        elif not score.lstrip('-').isdigit():
            errors['score'] = 'คะแนนต้องเป็นตัวเลข'
        elif not (0 <= int(score) <= 100):
            errors['score'] = 'คะแนนต้องอยู่ระหว่าง 0-100'

        if errors:
            return render(request, 'myapp/form.html', {
                'errors': errors,
                'stdid': stdid,
                'name': name,
                'score': score,
            })

        Student.objects.create(stdid=stdid, name=name, score=int(score))
        messages.success(request, f'เพิ่มข้อมูลนักศึกษา {name} เรียบร้อยแล้ว')
        return redirect('display')
    else:
        return render(request, 'myapp/form.html')


def edit(request, student_id):
    student = get_object_or_404(Student, id=student_id)

    if request.method == 'POST':
        stdid = request.POST.get('stdid', '').strip()
        name = request.POST.get('name', '').strip()
        score = request.POST.get('score', '').strip()

        errors = {}
        if not stdid:
            errors['stdid'] = 'กรุณากรอกรหัสนักศึกษา'
        if not name:
            errors['name'] = 'กรุณากรอกชื่อ-นามสกุล'
        if not score:
            errors['score'] = 'กรุณากรอกคะแนน'
        elif not score.lstrip('-').isdigit():
            errors['score'] = 'คะแนนต้องเป็นตัวเลข'
        elif not (0 <= int(score) <= 100):
            errors['score'] = 'คะแนนต้องอยู่ระหว่าง 0-100'

        if errors:
            return render(request, 'myapp/edit.html', {
                'stdEdit': student,
                'errors': errors,
                'stdid': stdid,
                'name': name,
                'score': score,
            })

        student.stdid = stdid
        student.name = name
        student.score = int(score)
        student.save()
        messages.success(request, f'แก้ไขข้อมูลนักศึกษา {name} เรียบร้อยแล้ว')
        return redirect('display')
    else:
        return render(request, 'myapp/edit.html', {'stdEdit': student})


def delete(request, student_id):
    student = get_object_or_404(Student, id=student_id)
    name = student.name
    student.delete()
    messages.success(request, f'ลบข้อมูลนักศึกษา {name} เรียบร้อยแล้ว')
    return redirect('display')
