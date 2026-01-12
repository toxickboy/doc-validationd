from typing import Optional, Literal, Union
from pydantic import BaseModel, Field

class AadhaarData(BaseModel):
    document_type: Literal["aadhaar_card"] = Field(..., description="Type of the document, must be 'aadhaar_card'")
    name: Optional[str] = Field(None, description="Name of the person")
    date_of_birth: Optional[str] = Field(None, description="Date of birth in DD/MM/YYYY format")
    address: Optional[str] = Field(None, description="Address extracted from the card")
    aadhaar_number: Optional[str] = Field(None, description="12 digit Aadhaar number")
    gender: Optional[str] = Field(None, description="Gender of the person")

class PanCardData(BaseModel):
    document_type: Literal["pan_card"] = Field(..., description="Type of the document, must be 'pan_card'")
    pan_number: Optional[str] = Field(None, description="Permanent Account Number (PAN)")
    name: Optional[str] = Field(None, description="Name of the person")
    fathers_name: Optional[str] = Field(None, description="Father's name")
    date_of_birth: Optional[str] = Field(None, description="Date of birth in DD/MM/YYYY format")

class UnknownDocument(BaseModel):
    document_type: Literal["unknown"] = Field(..., description="If the document is neither Aadhaar nor PAN")
    error: str = Field(..., description="Reason why it is unknown or unreadable")

class ExtractionResponse(BaseModel):
    filename: str
    data: Union[AadhaarData, PanCardData, UnknownDocument]
