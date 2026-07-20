import torch
from diffusers import StableDiffusionXLPipeline

_pipeline = None


def _load_pipeline():
    global _pipeline
    if _pipeline is None:
        _pipeline = StableDiffusionXLPipeline.from_pretrained(
            "stabilityai/stable-diffusion-xl-base-1.0",
            torch_dtype=torch.float16,
        )
        _pipeline.to("cuda")
    return _pipeline


def generate_character_image(prompt: str):
    pipeline = _load_pipeline()
    result = pipeline(prompt=prompt)
    image = result.images[0]
    return image
