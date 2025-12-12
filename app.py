from fastapi import FastAPI
from fastapi.responses import JSONResponse
from pydantic import BaseModel,Field,computed_field
from typing import Annotated, Literal, Optional
import pickle
import pandas as pd

# # PATCH: Fix for models trained on older scikit-learn versions
# import sklearn.compose._column_transformer
# if not hasattr(sklearn.compose._column_transformer, '_RemainderColsList'):
#     class _RemainderColsList(list):
#         pass
#     sklearn.compose._column_transformer._RemainderColsList = _RemainderColsList

#import the ml model
with open('model.pkl', 'rb') as f:# read rb bcz its binary file 
    model = pickle.load(f)
app = FastAPI()

tier_1_cities = ["Mumbai", "Delhi", "Bangalore", "Chennai", "Kolkata", "Hyderabad", "Pune"]
tier_2_cities = [
    "Jaipur", "Chandigarh", "Indore", "Lucknow", "Patna", "Ranchi", "Visakhapatnam", "Coimbatore",
    "Bhopal", "Nagpur", "Vadodara", "Surat", "Rajkot", "Jodhpur", "Raipur", "Amritsar", "Varanasi",
    "Agra", "Dehradun", "Mysore", "Jabalpur", "Guwahati", "Thiruvananthapuram", "Ludhiana", "Nashik",
    "Allahabad", "Udaipur", "Aurangabad", "Hubli", "Belgaum", "Salem", "Vijayawada", "Tiruchirappalli",
    "Bhavnagar", "Gwalior", "Dhanbad", "Bareilly", "Aligarh", "Gaya", "Kozhikode", "Warangal",
    "Kolhapur", "Bilaspur", "Jalandhar", "Noida", "Guntur", "Asansol", "Siliguri"
]
 
# pydantic model to valiadate the incoming data
class UserInput(BaseModel):
    age: Annotated[int, Field(..., gt=0, lt=120, description="Age of the person", example=30)]
    weight:Annotated[float, Field(..., gt=0, description="Weight of the person in kilograms", example=70.5)]
    height:Annotated[float, Field(..., gt=0, description="Height of the person in centimeters", example=1.75)]
    income_lpa:Annotated[float, Field(..., gt=0, description="Annual income in lakhs", example=5.5)]
    smoker:Annotated[bool,Field(...,description='is user is smoker' )]
    city:Annotated[str, Field(..., description="City of residence", example="New York")]
    occupation:Annotated[Literal['retired','freelancer',"student","unemployed","private_job","government_job","business_owner",], Field(... ,description="Occupation of the person", example="Engineer")]

    @computed_field
    @property
    def bmi(self) -> float:
        bmi = round(self.weight / (self.height ** 2), 2)
        return bmi

    @computed_field
    @property   
    def lifestyle_risk(self) -> str:
        if self.smoker and self.bmi > 30:
            return "high"
        elif self.smoker or self.bmi > 27:
            return "medium"
        else:
            return "low"

    @computed_field
    @property
    def age_group(self) -> str:
        if self.age < 25:
           return "young"
        elif self.age < 45:
           return "adult"
        elif self.age < 60:
            return "middle_aged"
        return "senior"

    @computed_field
    @property
    def city_tier(self) -> int:
        if self.city in tier_1_cities:
            return 1
        elif self.city in tier_2_cities:
            return 2
        else:
           return 3

@app.post("/predict")
def predict_premium(data: UserInput):# in pydantic useris model name used as data type
    input_df = pd.DataFrame([{# this will send data in form of pandas dataframe as model.pkl is trained on pandas dataframe
       # in one row in that will pass dictaonary
        'bmi': data.bmi,
        'income_lpa': data.income_lpa,
        'lifestyle_risk': data.lifestyle_risk,
        'age_group': data.age_group,# in one row in that will pass dictaonary
        'city_tier': data.city_tier,
        'occupation': data.occupation
    }])
    prediction = model.predict(input_df)[0]# why [0] bcz it will return array of predictions and we need first element why need first elemeant bcz we are sending one row of data so only one prediction will be there
    return JSONResponse(status_code=200, content={"predicted_premium":prediction})
