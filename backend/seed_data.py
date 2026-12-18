import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from core.models import (
    User, EmergencyContact, SosAlert, SafeRouteReport,
    VerifiedPartner, Mentor, MentorshipRequest,
    CareerProfile, Job, Scholarship, LegalHealthResource, ServiceRating
)
from django.utils import timezone

def seed():
    print("Seeding database...")

    # Users
    if not User.objects.filter(username="admin").exists():
        admin = User.objects.create_superuser("admin", "admin@nariguard.org", "admin123", role="gov_admin", region="Delhi")
    else:
        admin = User.objects.get(username="admin")

    u1, _ = User.objects.get_or_create(username="ananya_s", defaults={"email": "ananya@example.com", "phone": "+919876543210", "role": "user", "region": "Delhi"})
    u2, _ = User.objects.get_or_create(username="priya_m", defaults={"email": "priya@example.com", "phone": "+919812345678", "role": "user", "region": "Bangalore"})
    m_user, _ = User.objects.get_or_create(username="dr_anita", defaults={"email": "anita.desai@google.com", "role": "mentor", "region": "Bangalore"})

    # Mentors
    Mentor.objects.get_or_create(
        user=m_user,
        defaults={
            "industry": "Software Engineering",
            "experience_years": 12,
            "focus_area": "Scalable Systems & Women in Tech Tech Leads",
            "availability": "Weekends 10 AM - 12 PM",
            "verification_status": "verified"
        }
    )

    # Emergency Contacts
    EmergencyContact.objects.get_or_create(
        user=u1,
        name="Sunita Sharma (Mother)",
        defaults={"phone": "+919876500001", "relation": "Mother", "verified": True}
    )

    # SOS Alerts
    SosAlert.objects.get_or_create(
        lat=28.6139,
        lng=77.2090,
        defaults={"status": "resolved", "admin_message": "Central Police Patrol dispatched in 2 mins. Situation resolved safely."}
    )
    SosAlert.objects.get_or_create(
        lat=19.0760,
        lng=72.8777,
        defaults={"status": "active", "admin_message": None}
    )

    # Safe Route Reports
    SafeRouteReport.objects.get_or_create(
        lat=28.5355,
        lng=77.3910,
        time_of_day="Night",
        defaults={"safety_rating": 4, "comment": "Well lit street with active police kiosk near station."}
    )

    # Verified Partners
    VerifiedPartner.objects.get_or_create(
        name="Delhi Police Women Kiosk",
        defaults={"type": "police", "contact_info": "1091 / +91-11-23317004", "region": "Delhi", "verification_status": "verified"}
    )
    VerifiedPartner.objects.get_or_create(
        name="Safecity NGO",
        defaults={"type": "ngo", "contact_info": "support@safecity.in", "region": "National", "verification_status": "verified"}
    )

    # Jobs
    Job.objects.get_or_create(
        title="Senior Software Engineer - Diversity Hiring",
        company="Microsoft",
        defaults={"region": "Remote", "remote": True, "source": "Women in Tech Drive"}
    )
    Job.objects.get_or_create(
        title="Associate Product Manager",
        company="Razorpay",
        defaults={"region": "Bangalore", "remote": False, "source": "NariGuard Career Portal"}
    )

    # Service Ratings
    if not ServiceRating.objects.filter(service_name="Police Response (100)", rating=5).exists():
        ServiceRating.objects.create(
            service_name="Police Response (100)",
            rating=5,
            feedback="Quick response time of under 4 minutes during emergency alert."
        )
    if not ServiceRating.objects.filter(service_name="Women Helpline (1091)", rating=4).exists():
        ServiceRating.objects.create(
            service_name="Women Helpline (1091)",
            rating=4,
            feedback="Helpful operator guided through filing Zero FIR."
        )

    print("Seeding completed successfully!")

if __name__ == '__main__':
    seed()
