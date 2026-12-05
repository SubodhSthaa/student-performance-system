import pytest
from models import db, User, Student
from werkzeug.security import generate_password_hash

def test_login_logout(client, app):
    # 1. Create a test user directly in the database
    with app.app_context():
        user = User(username='testteacher', password_hash=generate_password_hash('testpass'), role='teacher')
        db.session.add(user)
        db.session.commit()

    # 2. Test Login
    response = client.post('/login', data={
        'username': 'testteacher',
        'password': 'testpass'
    }, follow_redirects=True)
    
    assert response.status_code == 200
    # Should land on the Teacher Dashboard
    assert b'Teacher Dashboard' in response.data

    # 3. Test Logout
    response = client.get('/logout', follow_redirects=True)
    assert b'You have been logged out' in response.data
    assert b'System Login' in response.data 

def test_protected_route_without_login(client):
    # Try to access admin dashboard without logging in
    response = client.get('/admin/dashboard', follow_redirects=True)
    assert b'Please log in to access this page.' in response.data
    assert b'System Login' in response.data 

def test_role_based_access(client, app):
    # 1. Create a student user AND their profile
    with app.app_context():
        user = User(username='teststudent', password_hash=generate_password_hash('testpass'), role='student')
        db.session.add(user)
        db.session.flush() # Generate user.id before creating profile
        
        student = Student(user_id=user.id, name='Test Student', email='ts@test.com', semester=1)
        db.session.add(student)
        db.session.commit()

    # 2. Log in as the student
    client.post('/login', data={
        'username': 'teststudent',
        'password': 'testpass'
    })

    # 3. Try to access the Admin dashboard (should be blocked)
    response = client.get('/admin/dashboard', follow_redirects=True)
    
    # The decorator flashes the message and redirects to main.index,
    # which then redirects to student.dashboard where the message is displayed.
    assert b'You do not have permission to access this page.' in response.data