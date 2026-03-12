from fastapi import APIRouter
from app.models.schemas import ImagePair

router = APIRouter(prefix="/properties", tags=["properties"])

@router.post("/{property_id}/upload-pair", response_model=dict)
def upload_image_pair(property_id: str, image_pair: ImagePair):
    # Here you would typically save the image pair to a database
    # For now, we'll just return the compliance_id to confirm validation
    return {
        "message": "Image pair uploaded successfully",
        "property_id": property_id,
        "compliance_id": image_pair.compliance_id
    }
