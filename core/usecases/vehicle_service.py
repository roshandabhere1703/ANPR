"""Use-case layer for vehicle-related operations.

This module contains business logic that coordinates repositories (ports).
"""
from pathlib import Path

from core.entities import VehicleRegistrationEntity, VehicleAttendanceEntity
from core.ports.plate_detector import PlateDetectorPort
from core.ports.repositories import VehicleRepositoryPort


def normalize_vehicle_number(vehicle: str) -> str:
    return str(vehicle).strip().upper()


def register_vehicle(repo: VehicleRepositoryPort, vehicle_number: str, owner_name: str, image_filename: str) -> VehicleRegistrationEntity:
    vn = normalize_vehicle_number(vehicle_number)
    if repo.exists(vn):
        raise ValueError("vehicle_exists")
    ent = VehicleRegistrationEntity(vehicle_number=vn, owner_name=owner_name, image_filename=image_filename)
    return repo.add_registration(ent)


def mark_attendance(repo: VehicleRepositoryPort, vehicle_number: str, image_filename: str):
    vn = normalize_vehicle_number(vehicle_number)
    if not repo.exists(vn):
        raise ValueError("vehicle_not_registered")
    owner = repo.get_owner(vn) or "Unknown"
    ent = VehicleAttendanceEntity(vehicle_number=vn, owner_name=owner, image_filename=image_filename)
    return repo.add_attendance(ent)


def mark_attendance_from_image(
    repo: VehicleRepositoryPort,
    detector: PlateDetectorPort,
    image_path: Path,
    image_filename: str,
) -> VehicleAttendanceEntity:
    detected_plate = detector.detect(image_path)
    if not detected_plate:
        raise ValueError("plate_not_detected")
    return mark_attendance(repo=repo, vehicle_number=detected_plate, image_filename=image_filename)


def list_registrations(repo: VehicleRepositoryPort, skip: int = 0, limit: int = 100):
    return repo.list_registrations(skip=skip, limit=limit)


def get_counts(repo: VehicleRepositoryPort):
    return repo.counts()
