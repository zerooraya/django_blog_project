@echo off
echo ========================================
echo    Django Blog - Starting Server...
echo ========================================
echo.

IF NOT EXIST venv (
    echo Creating virtual environment...
    python -m venv venv
)

echo Activating virtual environment...
call venv\Scripts\activate

echo Installing dependencies...
pip install -q django pillow django-crispy-forms crispy-bootstrap4 django-cors-headers django-taggit

echo Running migrations...
python manage.py migrate

echo.
echo ========================================
echo  Server starting at http://127.0.0.1:8000
echo  Press Ctrl+C to stop
echo ========================================
echo.
python manage.py runserver
