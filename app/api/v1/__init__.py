from fastapi import APIRouter

router = APIRouter()

from app.api.v1 import endpoints
# This import needs to be fixed in the next step when we create endpoints.py
# For now, we will create the file structure first.
