from pydantic import BaseModel, Field, EmailStr, AnyUrl
from typing import Annotated, Optional, List, Dict
class Patient(BaseModel):

    name: Annotated[
        str,
        Field(
            max_length=50,
            title='Name of the patient',
            description='Give the name of the patient in less than 50 chars',
            examples=['Nitish', 'Amit']
        )
    ]

    email: str

    linkedin_url: AnyUrl  ## validate url

    age: int = Field(gt=0, lt=120)

    weight: Annotated[float, Field(gt=0, strict=True)]

    married: Annotated[
        bool,
        Field(default=None, description='Is the patient married or not')
    ]

    allergies: Annotated[
        Optional[List[str]],
        Field(default=None, max_length=5)
    ]

    contact_details: Dict[str, str]

def insert_patient(patient: Patient):
    print(patient.name)
    print(patient.email)
    print(patient.linkedin_url)
    print(patient.age)
    print(patient.weight)
    print(patient.married)
    print(patient.allergies)
    print(patient.contact_details)
    print('Added in DB')


def update_patient(patient: Patient):
    print(patient.name)
    print(patient.email)
    print(patient.linkedin_url)
    print(patient.age)
    print(patient.weight)
    print(patient.married)
    print(patient.allergies)
    print(patient.contact_details)
    print('Updated in DB')

patient_info = {
    "name": "Ritesh",
    "email": "ritesh@example.com",
    "linkedin_url": "https://www.linkedin.com/in/ritesh",
    "age": 21,
    "weight": 63.5,
    "married": False,
    "allergies": ["Dust", "Peanuts"],
    "contact_details": {
        "phone": "9876543210",
        "emergency_contact": "9123456780"
    }
}
pateient1=Patient(**patient_info)
insert_patient(pateient1)
   