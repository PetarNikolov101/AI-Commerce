import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

from app.schemas import CampaignText, AssetType

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
MODEL = os.getenv("GEMINI_MODEL")  # check AI Studio for current model names


async def generate_campaign_text(
    description: str,
    style_notes: str,
    asset_types: list[AssetType],
    images: list[tuple[bytes, str]],  # (bytes, mime_type)
) -> CampaignText:
    wanted = ", ".join(a.value for a in asset_types)
    prompt = f"""You are a marketing copywriter and art director.
Create campaign copy for the product below.

Product description: {description}
Style notes from the customer: {style_notes or "none"}
Requested assets: {wanted}

Only fill product_description, instagram_caption and facebook_caption
if they are relevant to the requested assets; otherwise leave them empty.
Use the attached product photos to understand what the product looks like."""

    parts = [types.Part.from_bytes(data=data, mime_type=mime) for data, mime in images]
    parts.append(prompt)

    response = await client.aio.models.generate_content(
        model=MODEL,
        contents=parts,
        config=types.GenerateContentConfig(
            response_mime_type="application/json",
            response_schema=CampaignText,
        ),
    )
    return response.parsed