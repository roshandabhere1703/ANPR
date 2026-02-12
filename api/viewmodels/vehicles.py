from datetime import datetime

from pydantic import BaseModel


class RegisterVehicleResponseVM(BaseModel):
    success: bool
    message: str


class AttendanceSuccessResponseVM(BaseModel):
    success: bool
    message: str
    vehicle_number: str
    owner_name: str
    timestamp: datetime


class AttendanceDeniedResponseVM(BaseModel):
    success: bool
    message: str
    detected_vehicle: str

