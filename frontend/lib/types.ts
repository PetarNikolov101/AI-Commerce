export type AssetType =
  | "poster"
  | "instagram_post"
  | "instagram_story"
  | "facebook_post"
  | "facebook_story"
  | "product_description"
  | "flier"
  | "sticker";

export interface CampaignText {
  product_name: string;
  headline: string;
  tagline: string;
  product_description: string;
  instagram_caption: string;
  facebook_caption: string;
  hashtags: string[];
  color_palette: string[];
  visual_direction: string;
}