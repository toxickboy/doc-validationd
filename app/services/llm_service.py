from typing import List, Union
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage
from app.core.config import settings
from app.schemas.extraction import AadhaarData, PanCardData, UnknownDocument

# Initialize the model
llm = ChatOpenAI(
    model="gpt-4o",
    temperature=0,
    api_key=settings.OPENAI_API_KEY,
    max_tokens=1024
)

# We use a Union type for structured output. 
# LangChain/Pydantic interaction can sometimes be tricky with top-level Unions, 
# so we wrap it or handle it carefully. 
# A robust pattern is to provide a "discriminator" style instruction.

async def extract_document_data(base64_images: List[str]) -> Union[AadhaarData, PanCardData, UnknownDocument]:
    if not base64_images:
        return UnknownDocument(document_type="unknown", error="No images provided")

    # Prepare logic to bind robust structured output
    # We will try to let the model choose the correct schema from the Union.
    structured_llm = llm.with_structured_output(Union[AadhaarData, PanCardData, UnknownDocument])

    content_blocks = []
    content_blocks.append({"type": "text", "text": "Analyze these images. Identify if this is an Aadhaar Card or a PAN Card. Extract all visible details according to the schema. If unclear, return Unknown."})
    
    for img_str in base64_images:
        content_blocks.append({
            "type": "image_url",
            "image_url": {"url": img_str, "detail": "high"}
        })

    message = HumanMessage(content=content_blocks)

    try:
        response = await structured_llm.ainvoke([message])
        return response
    except Exception as e:
        # Fallback in case of parsing error
        return UnknownDocument(document_type="unknown", error=str(e))
