from pydantic import BaseModel, EmailStr, Field

class LeadCreate(BaseModel):
    organization_id: int
    email: EmailStr
    status: str = "new"
    score: int = Field(default=0, ge=0, le=100)

class WorkflowCreate(BaseModel):
    organization_id: int
    name: str = Field(min_length=1, max_length=255)
    trigger: str = Field(min_length=1, max_length=128)
    definition: dict = Field(default_factory=dict)

class LeadOut(BaseModel):
    id: int
    email: str
    status: str
    score: int

class WorkflowOut(BaseModel):
    id: int
    name: str
    trigger: str
