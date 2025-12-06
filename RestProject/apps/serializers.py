from rest_framework import serializers
class EmployeeSerializers(serializers.Serializer):
    eno = serializers.IntegerField()
    ename = serializers.CharField(max_length=30)
    esal = serializers.FloatField()
    eaddr = serializers.CharField(max_length=30)