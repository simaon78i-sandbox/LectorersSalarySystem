from pydantic import BaseModel,Field

class Day(BaseModel):
    start : int = Field(ge=8)
    end : int = Field(le=18)
    
    
class Availability(BaseModel):
    sunday  : Day | None = None
    monday : Day | None = None
    tuseday : Day | None = None
    wednesday: Day | None = None
    thursday: Day | None = None
    
class Lecturer(BaseModel):
    name: str = Field(min_length=1,pattern=r'\S')
    hourly_rate : float = Field(gt=0)
    availability : Availability

    
    