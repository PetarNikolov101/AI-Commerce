from enum import Enum
from pydantic import BaseModel, Field


class AssetType(str, Enum):
    poster = "poster"
    instagram_post = "instagram_post"
    instagram_story = "instagram_story"
    facebook_post = "facebook_post"
    facebook_story = "facebook_story"
    x_post = "x_post"
    product_description = "product_description"
    flier = "flier"
    sticker = "sticker"


class CampaignText(BaseModel):
    #text returned by gemini
    product_name: str
    headline: str = Field(description="Short, punchy, max 8 words")
    tagline: str = Field(description="One line supporting the headline")
    product_description: str = Field(default="", description="2-3 paragraphs, only if requested")
    instagram_caption: str = Field(default="", description="Caption with emojis, only if requested")
    facebook_caption: str = Field(default="", description="Only if requested")
    hashtags: list[str] = Field(default_factory=list)
    color_palette: list[str] = Field(description="3-4 hex colors that suit the product and style")
    visual_direction: str = Field(description="One sentence describing the look of the visuals")