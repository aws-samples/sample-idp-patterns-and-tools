# Define Pydantic models for accident report data
from pydantic import BaseModel, EmailStr
from datetime import date, time
from typing import Optional, List

# Basic person information
class Person(BaseModel):
    last_name: str
    first_name: str
    address: str
    postal_code: str
    country: str
    phone: Optional[str]
    email: Optional[EmailStr] = None

# Vehicle information
class Vehicle(BaseModel):
    make_model: str
    registration_number: str
    country_of_registration: str
    vehicle_type: str

# Insurance details
class Insurance(BaseModel):
    company_name: str
    policy_number: str
    validity_date_from: Optional[date] = None
    validity_date_to: Optional[date] = None
    agency_or_broker: Optional[str]

# Driver information (combines person and license data)
class Driver(BaseModel):
    person: Person
    date_of_birth: date
    driving_license_number: str
    license_valid_until: date
    license_categories: List[str]

# Damage assessment
class Damage(BaseModel):
    visible_damage: Optional[str]
    other_remarks: Optional[str]

# Accident circumstances and observations
class AccidentCircumstance(BaseModel):
    boxes_checked_a: List[int]  # Checkbox selections for driver A
    boxes_checked_b: List[int]  # Checkbox selections for driver B
    sketch_description: str
    observations_a: Optional[str]
    observations_b: Optional[str]

# Witness information
class Witness(BaseModel):
    name: str
    phone: Optional[str] = None
    email: Optional[EmailStr] = None

# Complete accident report structure
class AccidentReport(BaseModel):
    # Basic accident information
    accident_date: date
    accident_time: time
    location: str
    country: str
    material_damage: bool
    witnesses: List[Witness]

    # Vehicle A information (complete set)
    vehicle_a_driver: Driver
    vehicle_a_insurance: Insurance
    vehicle_a_vehicle: Vehicle
    vehicle_a_damage: Damage

    # Vehicle B information (complete set)
    vehicle_b_driver: Driver
    vehicle_b_insurance: Insurance
    vehicle_b_vehicle: Vehicle
    vehicle_b_damage: Damage

    # Accident circumstances and observations
    circumstances: AccidentCircumstance