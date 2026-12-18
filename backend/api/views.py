from rest_framework import viewsets
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import AllowAny, IsAuthenticatedOrReadOnly
import os

from core.models import (
    User, EmergencyContact, SosAlert, SafeRouteReport,
    VerifiedPartner, Mentor, MentorshipRequest,
    CareerProfile, Job, Scholarship, LegalHealthResource, ResumeUpload, ServiceRating
)
from .serializers import (
    UserSerializer, EmergencyContactSerializer, SosAlertSerializer, SafeRouteReportSerializer,
    VerifiedPartnerSerializer, MentorSerializer, MentorshipRequestSerializer,
    CareerProfileSerializer, JobSerializer, ScholarshipSerializer, LegalHealthResourceSerializer, ResumeUploadSerializer, ServiceRatingSerializer
)

class UserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [AllowAny]

class EmergencyContactViewSet(viewsets.ModelViewSet):
    queryset = EmergencyContact.objects.all()
    serializer_class = EmergencyContactSerializer
    permission_classes = [AllowAny]

class SosAlertViewSet(viewsets.ModelViewSet):
    queryset = SosAlert.objects.all()
    serializer_class = SosAlertSerializer
    permission_classes = [AllowAny]

class SafeRouteReportViewSet(viewsets.ModelViewSet):
    queryset = SafeRouteReport.objects.all()
    serializer_class = SafeRouteReportSerializer
    permission_classes = [AllowAny]

class VerifiedPartnerViewSet(viewsets.ModelViewSet):
    queryset = VerifiedPartner.objects.all()
    serializer_class = VerifiedPartnerSerializer
    permission_classes = [AllowAny]

class MentorViewSet(viewsets.ModelViewSet):
    queryset = Mentor.objects.all()
    serializer_class = MentorSerializer
    permission_classes = [AllowAny]

class MentorshipRequestViewSet(viewsets.ModelViewSet):
    queryset = MentorshipRequest.objects.all()
    serializer_class = MentorshipRequestSerializer
    permission_classes = [AllowAny]

class CareerProfileViewSet(viewsets.ModelViewSet):
    queryset = CareerProfile.objects.all()
    serializer_class = CareerProfileSerializer
    permission_classes = [AllowAny]

class JobViewSet(viewsets.ModelViewSet):
    queryset = Job.objects.all()
    serializer_class = JobSerializer
    permission_classes = [AllowAny]

class ScholarshipViewSet(viewsets.ModelViewSet):
    queryset = Scholarship.objects.all()
    serializer_class = ScholarshipSerializer
    permission_classes = [AllowAny]

class LegalHealthResourceViewSet(viewsets.ModelViewSet):
    queryset = LegalHealthResource.objects.all()
    serializer_class = LegalHealthResourceSerializer
    permission_classes = [AllowAny]

class ResumeUploadViewSet(viewsets.ModelViewSet):
    queryset = ResumeUpload.objects.all()
    serializer_class = ResumeUploadSerializer
    permission_classes = [AllowAny]

class ServiceRatingViewSet(viewsets.ModelViewSet):
    queryset = ServiceRating.objects.all()
    serializer_class = ServiceRatingSerializer
    permission_classes = [AllowAny]

class AIChatbotView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        query = request.data.get('query', '')
        if not query:
            return Response({'error': 'Query is required'}, status=400)

        api_key = os.environ.get("GEMINI_API_KEY")
        prompt = query + " (Please provide a concise, structured response suitable for a women's empowerment platform providing career guidance, safety tips, or legal/health education.)"

        try:
            from google import genai
            client = genai.Client(api_key=api_key)
            response = client.models.generate_content(
                model='gemini-3.5-flash-lite',
                contents=prompt
            )
            text = response.text
            return Response({'response': text if text else "Thank you for asking! Stay safe and empowered."})
        except Exception as e:
            print(f"Gemini API ERROR: {type(e).__name__}: {e}")
            return Response(
                {"error": "AI service is temporarily unavailable. Please try again later."},
                status=503
            )





