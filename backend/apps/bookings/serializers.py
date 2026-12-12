from rest_framework import serializers

from .models import Subscription


class SubscriptionSerializer(serializers.ModelSerializer):
    student_name = serializers.CharField(source='student.full_name', read_only=True)
    student_national_id = serializers.CharField(source='student.national_id', read_only=True)
    student_phone = serializers.CharField(source='student.phone', read_only=True)
    route_name = serializers.CharField(source='route.name', read_only=True)
    destination_name = serializers.CharField(source='route.destination.name', read_only=True)
    return_destination_name = serializers.CharField(source='route.effective_return_destination.name', read_only=True)
    university_name = serializers.CharField(source='university.name', read_only=True)
    pickup_name = serializers.CharField(source='pickup_point.name', read_only=True)
    pickup_center = serializers.CharField(source='pickup_point.center', read_only=True)
    pickup_center_display = serializers.CharField(source='pickup_point.get_center_display', read_only=True)
    morning_slot_name = serializers.CharField(source='morning_slot.name', read_only=True)
    return_slot_name = serializers.CharField(source='return_slot.name', read_only=True)
    type_display = serializers.CharField(source='get_subscription_type_display', read_only=True)
    status_display = serializers.CharField(source='get_status_display', read_only=True)
    method_name = serializers.CharField(source='payment_method.name', read_only=True)

    class Meta:
        model = Subscription
        fields = [
            'id', 'student', 'student_name', 'student_national_id', 'student_phone',
            'subscription_type', 'type_display', 'route', 'route_name',
            'destination_name', 'return_destination_name', 'university', 'university_name',
            'pickup_point', 'pickup_name', 'pickup_center', 'pickup_center_display',
            'morning_slot', 'morning_slot_name', 'return_slot', 'return_slot_name',
            'amount', 'status', 'status_display',
            'payment_method', 'method_name', 'payment_reference', 'payment_proof',
            'submitted_at', 'verified_at', 'verified_by', 'rejection_reason',
            'whatsapp_notified_at', 'valid_until', 'surcharge_paid', 'surcharge_paid_at',
            'created_at',
        ]
        read_only_fields = [
            'status', 'submitted_at', 'verified_at', 'verified_by', 'created_at',
            'whatsapp_notified_at', 'valid_until', 'surcharge_paid', 'surcharge_paid_at',
        ]


class SubscriptionCreateSerializer(serializers.ModelSerializer):
    """Term/monthly is created without a slot — the student picks the slot per-day
    from the attendance screen. The optional morning_slot/return_slot on the model
    are kept for the initial fixed-seat lock's default when the admin approves."""
    class Meta:
        model = Subscription
        fields = [
            'id', 'subscription_type', 'route', 'university', 'pickup_point',
            'morning_slot', 'return_slot', 'amount',
        ]
        extra_kwargs = {'morning_slot': {'required': False}, 'return_slot': {'required': False}}

    def create(self, validated_data):
        request = self.context['request']
        return Subscription.objects.create(student=request.user, **validated_data)
