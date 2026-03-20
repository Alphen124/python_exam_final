# ระบบจัดการข้อมูลนักศึกษา - Django Web App

## วิธี Deploy บน PythonAnywhere

### ขั้นตอนที่ 1 — เตรียมไฟล์
1. บีบอัดโฟลเดอร์ `studentproject` ทั้งหมดเป็น `studentproject.zip`

### ขั้นตอนที่ 2 — สมัครและตั้งค่า PythonAnywhere
1. ไปที่ https://www.pythonanywhere.com/ → สมัคร Beginner (Free)
2. ไปที่เมนู **Web** → **Add new web app**
3. เลือก **Django** และ Python 3.x
4. ตั้งชื่อโปรเจกต์เป็น `mysite` (ค่า default) แล้วกด Next

### ขั้นตอนที่ 3 — อัพโหลดโปรเจกต์
1. ไปที่เมนู **Files**
2. ลบโฟลเดอร์ `mysite/` ที่สร้างไว้โดยอัตโนมัติออก
3. กดปุ่ม **Upload a file** → เลือกไฟล์ `studentproject.zip`
4. คลิก **Open Bash console here** แล้วพิมพ์:
   ```
   unzip studentproject.zip
   ```

### ขั้นตอนที่ 4 — ตั้งค่า Web App
1. ไปที่เมนู **Web** เลื่อนลงหา **Code**
2. แก้ไข **Source code**: เปลี่ยนเป็น `/home/<username>/studentproject`
3. คลิกที่ **WSGI configuration file** แล้วแก้ไข:
   ```python
   project_home = '/home/<username>/studentproject'
   os.environ['DJANGO_SETTINGS_MODULE'] = 'studentproject.settings'
   ```
4. กด **Save** (มุมขวาบน)

### ขั้นตอนที่ 5 — แก้ไข settings.py
ไปที่ Files → `studentproject/studentproject/settings.py` แก้ไข:
```python
ALLOWED_HOSTS = ['<username>.pythonanywhere.com']
STATIC_ROOT = '/home/<username>/studentproject/static'
```
แทน `<username>` ด้วยชื่อบัญชีของคุณ

### ขั้นตอนที่ 6 — Migrate ฐานข้อมูล
ใน Bash console พิมพ์:
```bash
cd studentproject
python manage.py migrate
python manage.py collectstatic --noinput
python manage.py createsuperuser
```

### ขั้นตอนที่ 7 — Reload
กลับไปที่เมนู **Web** แล้วกดปุ่ม **Reload** (สีเขียว)

เปิดเว็บไซต์ที่ `https://<username>.pythonanywhere.com/`

---

## รัน Local (Windows)
```bash
cd python\studentproject
pip install django
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```
เปิดเบราว์เซอร์ไปที่ http://127.0.0.1:8000/
