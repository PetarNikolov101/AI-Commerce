from fastapi import FastAPI, File, Form, UploadFile, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from app.schemas import AssetType, CampaignText
from app.services.gemini import generate_campaign_text

app = FastAPI(title="AI Campaign Generator")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods=["*"],
    allow_headers=["*"],
)

MAX_IMAGES = 4
MAX_IMAGE_BYTES = 5 * 1024 * 1024  # 5 MB


@app.post("/campaigns", response_model=CampaignText)
async def create_campaign(
    asset_types: list[AssetType] = Form(...),
    description: str = Form(...),
    style_notes: str = Form(""),
    images: list[UploadFile] = File(default=[]),
):
    if len(images) > MAX_IMAGES:
        raise HTTPException(400, f"Max {MAX_IMAGES} images")

    loaded = []
    for img in images:
        if img.content_type not in ("image/jpeg", "image/png", "image/webp"):
            raise HTTPException(400, "Only JPEG, PNG or WebP images")
        data = await img.read()
        if len(data) > MAX_IMAGE_BYTES:
            raise HTTPException(400, "Image too large (max 5 MB)")
        loaded.append((data, img.content_type))

    return await generate_campaign_text(description, style_notes, asset_types, loaded)