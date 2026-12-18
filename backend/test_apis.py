import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from rest_framework.test import APIClient
import json

client = APIClient()

def run_tests():
    print("--- TESTING ALL API ENDPOINTS ---")
    
    # 1. Users API
    res = client.get('/api/users/')
    assert res.status_code == 200, f"Users GET failed: {res.status_code} {res.data}"
    print("[PASS] GET /api/users/ ->", len(res.data), "users found")

    import time
    uname = f"test_user_{int(time.time())}"
    res = client.post('/api/users/', {'username': uname, 'email': f'{uname}@test.com', 'role': 'user'}, format='json')
    assert res.status_code == 201, f"Users POST failed: {res.status_code} {res.data}"
    print("[PASS] POST /api/users/")

    # 2. SOS Alerts API
    res = client.get('/api/sos-alerts/')
    assert res.status_code == 200, f"SOS GET failed: {res.status_code}"
    print("[PASS] GET /api/sos-alerts/ ->", len(res.data), "alerts found")

    res = client.post('/api/sos-alerts/', {'lat': 28.6, 'lng': 77.2, 'status': 'active'}, format='json')
    assert res.status_code == 201, f"SOS POST failed: {res.status_code} {res.data}"
    alert_id = res.data['id']
    print(f"[PASS] POST /api/sos-alerts/ -> created alert id {alert_id}")

    res = client.patch(f'/api/sos-alerts/{alert_id}/', {'admin_message': 'Rescue Team En Route'}, format='json')
    assert res.status_code == 200, f"SOS PATCH failed: {res.status_code}"
    print(f"[PASS] PATCH /api/sos-alerts/{alert_id}/")

    # 3. Ratings API
    res = client.get('/api/ratings/')
    assert res.status_code == 200, f"Ratings GET failed: {res.status_code}"
    print("[PASS] GET /api/ratings/ ->", len(res.data), "ratings found")

    res = client.post('/api/ratings/', {'service_name': 'Police Response (100)', 'rating': 5, 'feedback': 'Great service!'}, format='json')
    assert res.status_code == 201, f"Ratings POST failed: {res.status_code} {res.data}"
    print("[PASS] POST /api/ratings/")

    # 4. Safe Routes API
    res = client.get('/api/safe-routes/')
    assert res.status_code == 200, f"Safe Routes GET failed: {res.status_code}"
    print("[PASS] GET /api/safe-routes/")

    res = client.post('/api/safe-routes/', {'lat': 28.5, 'lng': 77.1, 'safety_rating': 5, 'time_of_day': 'Night', 'comment': 'Safe street'}, format='json')
    assert res.status_code == 201, f"Safe Routes POST failed: {res.status_code} {res.data}"
    print("[PASS] POST /api/safe-routes/")

    # 5. Verified Partners API
    res = client.get('/api/verified-partners/')
    assert res.status_code == 200
    print("[PASS] GET /api/verified-partners/")

    # 6. Mentors & Mentorship Requests API
    res = client.get('/api/mentors/')
    assert res.status_code == 200
    print("[PASS] GET /api/mentors/")

    res = client.post('/api/mentorship-requests/', {'status': 'pending'}, format='json')
    assert res.status_code == 201, f"Mentorship request POST failed: {res.status_code} {res.data}"
    print("[PASS] POST /api/mentorship-requests/")

    # 7. Jobs & Scholarships API
    res = client.get('/api/jobs/')
    assert res.status_code == 200
    print("[PASS] GET /api/jobs/")

    res = client.get('/api/scholarships/')
    assert res.status_code == 200
    print("[PASS] GET /api/scholarships/")

    # 8. Resources API
    res = client.get('/api/resources/')
    assert res.status_code == 200
    print("[PASS] GET /api/resources/")

    # 9. Resume Upload API
    res = client.post('/api/resumes/', {'cloudinary_url': 'http://example.com/resume.pdf'}, format='json')
    assert res.status_code == 201, f"Resume POST failed: {res.status_code} {res.data}"
    print("[PASS] POST /api/resumes/")

    # 10. AIChatbot API
    res = client.post('/api/chatbot/', {'query': 'What is POSH Act?'}, format='json')
    assert res.status_code == 200, f"Chatbot POST failed: {res.status_code} {res.data}"
    assert 'response' in res.data, "Chatbot response missing"
    print("[PASS] POST /api/chatbot/ -> response received:", res.data['response'][:60], "...")

    print("=== ALL API TESTS PASSED 100% SUCCESSFULLY WITH ZERO ERRORS ===")

if __name__ == '__main__':
    run_tests()
