from fastapi import FastAPI, Path
from fastapi.responses import JSONResponse
from fastapi.exceptions import HTTPException
from fastapi.params import Query
from typing import Annotated , Literal, Optional
from pydantic import BaseModel,Field,computed_field 
import json
app = FastAPI()

class Patient(BaseModel):
    id: Annotated[str, Field(..., description="Unique identifier for the patient", example="PAT-001")]
    name:Annotated[str, Field(..., description="Full name of the patient", example="John Doe")]
    age: Annotated[int, Field(...,gt=0,lt=120, description="Age of the patient", example=30)]
    gender: Annotated[Literal['male', 'female', 'other'], Field(..., description="Gender of the patient", example="male")]
    height: Annotated[float, Field(..., description="Height of the patient in centimeters", example=175.5)]
    weight: Annotated[float, Field(..., gt=0, description="Weight of the patient in kilograms", example=70.2)]

    @computed_field
    @property
    def bmi(self) -> float:
        bmi=round(self.weight / ((self.height / 100) ** 2), 2)
        return bmi 
    @computed_field
    @property   
    def verdict(self) -> str:
        if self.bmi < 18.5:
            return "Underweight"
        elif 18.5 <= self.bmi < 24.9:
            return "Normal weight"
        elif 25 <= self.bmi < 29.9:
            return "Overweight"
        else:
            return "Obesity"
        

#NEW PYDANTIC MODEL FOR UPDATION PURPOSE
class patientUpdate(BaseModel):
    name:Annotated[Optional[str], Field(default=None)]
    age: Annotated[Optional[int], Field(default=None,gt=0,lt=120)]
    gender: Annotated[Optional[Literal['male', 'female', 'other']], Field(default=None)]
    height: Annotated[Optional[float], Field(default=None)]     
    weight: Annotated[Optional[float], Field(default=None, gt=0)]   



def load_data():
    with open("patient.json",'r') as f:
        data = json.load(f)
    return data

def save_data(data):
    with open("patient.json", 'w') as f:
        json.dump(data, f, indent=4)

@app.get("/")
def hello():
   return {'message': "patient management system"}   
@app.get("/about")
def about():
   return {'message': "fully functional API to manage patient records"}
@app.get("/view")
def view():
    
    data = load_data()
    return data
@app.get('/patient/{patient_id}')
def view_patient(patient_id: str =Path(..., description="The ID of the patient to retrieve", example="PAT-001")):
    data = load_data()
    if patient_id in data:
         return data[patient_id]
    raise HTTPException(status_code=404, detail="Patient not found")
@app.get('/sort')
def sort_patients(sort_by: str =Query(..., description="The attribute to sort patients by", example="age"), order: str =Query("asc", description="Sort order: 'asc' for ascending, 'desc' for descending", example="asc")):          
   valid_fields={'height','weight','bmi'}
   if sort_by not in valid_fields:
          raise HTTPException(status_code=400, detail=f"Invalid sort_by field. Must be one of {valid_fields}")
   if order not in {'asc','desc'}:
        raise HTTPException(status_code=400, detail="Invalid order. Must be 'asc' or 'desc'")
   data = load_data()
   sort_order = 'asc' if order == 'asc' else 'desc'
   sorted_data = sorted(data.values(), key=lambda x: x.get(sort_by, 0), reverse=sort_order == 'desc')
   return sorted_data
@app.post('/create')
def create_patient(patient: Patient):# patient object of pydantic model form data collected by client send to pydantic model for validation
    # load existing data
    data = load_data()# data is existing python dict 
    # check if patient with same id already exists
    if patient.id in data:
        raise HTTPException(status_code=400, detail="Patient with this ID already exists")
    # add new patient record to database
    data[patient.id] = patient.model_dump(exclude=['id '])
    #convert pydantic model to dict by this patient.model_dump(exclude=['id ']) "PAT-001": { "name": "John Smith","age": 45} patient id act as the key and rest of the data is value
    #by creating new key value pair in dict where key is patient.id and value is patient data except id

    # save updated data back to file for this we should make utility function as likee load_data function 
    
    save_data(data)#calling thr utility function to save data
    return JSONResponse(status_code=201, content={"message": "Patient record created successfully"})

@app.put('/edit/{patient_id}')
def update_patient(patient_id: str, patient_update: patientUpdate):#patient_id is path parameter to identify which patient to update and patient_update is pydantic model object of class patientUpdate
    data = load_data()
    if patient_id not in data:
         raise HTTPException(status_code=404, detail="Patient not found")
    existing_patient_info= data[patient_id]# get existing patient data from data dict
    # to update fields only if they are provided in the request
    #first covert the patient_update pydantic model to dict
    #exclude_unset=True means only include fields that were explicitly set in the request which use dump only those fields which are provided in the request body to set for changing from their existing data and remove unsset fields which are not provided in the request body
    update_patient_info=patient_update.model_dump(exclude_unset=True)

    #update existing patient data with new values
    for key, value in update_patient_info.items():# loop on request body fields
        existing_patient_info[key] = value# update on existing data field with new value
    # due bmi and verdict change on the basis of height and weight so we need to recalculate them
    #so convert existing_patient_info to pydantic model of class Patient
    #along with new updated height and weight new bmi and verdict will be calculated
    #existing_patient_info->pydantic object -> updated bmi+verdict
    #->pydantic object to dict

#convert existing_patient_info to pydantic model of class Patient
   # patient_pydantic_obj=Patient(**existing_patient_info)will not work as id field is missing in existing_patient_info dict first add id field to existing_patient_info dict
    existing_patient_info['id']=patient_id
    patient_pydantic_obj=Patient(**existing_patient_info)
    # now convert pydantic object to dict   
    existing_patient_info = patient_pydantic_obj.model_dump(exclude={'id'})
# now update the data dict with updated existing_patient_info
    data[patient_id] = existing_patient_info

    save_data(data)

    return JSONResponse(status_code=200, content={"message": "Patient record updated successfully"})
 



@app.delete('/delete/{patient_id}') 
def delete_patient(patient_id:str):
    data= load_data()
    if patient_id not in data:
        raise HTTPException(status_code=404, detail="Patient not found")    
    del data[patient_id]
    save_data(data)
    return JSONResponse(status_code=200, content={"message": "Patient record deleted successfully"})