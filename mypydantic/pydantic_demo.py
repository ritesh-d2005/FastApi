from pydantic import BaseModel

class Patient(BaseModel):
    name:str
    age:int

def insert_patient(patient:Patient):
    print(patient.name)
    print(patient.age)
    print('added in Db')

def update_patient(patient:Patient):
        print(patient.name)
        print(patient.age)
        print('updated in Db')
patient_info={"name":"Ritesh","age":20}
pateient1=Patient(**patient_info)
insert_patient(pateient1)
   