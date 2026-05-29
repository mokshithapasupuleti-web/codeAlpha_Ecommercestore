#!/bin/bash
# ============================================
#  SETUP SCRIPT FOR MY STORE (Django)
#  Run this once to set up the project
# ============================================

echo "Step 1: Installing dependencies..."
pip install django pillow

echo ""
echo "Step 2: Running database migrations..."
python manage.py makemigrations
python manage.py migrate

echo ""
echo "Step 3: Adding sample products..."
python manage.py seed_products

echo ""
echo "Step 4: Creating admin user..."
echo "from django.contrib.auth.models import User; User.objects.create_superuser('admin', 'admin@example.com', 'admin123') if not User.objects.filter(username='admin').exists() else print('Admin already exists')" | python manage.py shell

echo ""
echo "============================================"
echo " SETUP COMPLETE!"
echo " Run the server:  python manage.py runserver"
echo " Open browser:    http://127.0.0.1:8000"
echo " Admin panel:     http://127.0.0.1:8000/admin"
echo " Admin login:     admin / admin123"
echo "============================================"
