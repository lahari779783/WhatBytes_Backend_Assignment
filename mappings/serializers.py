from rest_framework import serializers

from .models import PatientDoctorMapping
from patients.models import Patient
from doctors.models import Doctor


class MappingSerializer(serializers.ModelSerializer):
    class Meta:
        model = PatientDoctorMapping
        fields = "__all__"

    def validate(self, attrs):
        patient = attrs["patient"]
        doctor = attrs["doctor"]

        if not Patient.objects.filter(id=patient.id).exists():
            raise serializers.ValidationError(
                {"patient": "Patient does not exist."}
            )

        if not Doctor.objects.filter(id=doctor.id).exists():
            raise serializers.ValidationError(
                {"doctor": "Doctor does not exist."}
            )

        if PatientDoctorMapping.objects.filter(
            patient=patient,
            doctor=doctor
        ).exists():
            raise serializers.ValidationError(
                "This patient is already assigned to this doctor."
            )

        return attrs