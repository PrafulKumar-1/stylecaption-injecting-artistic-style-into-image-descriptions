import torch
from transformers import VisionEncoderDecoderModel, ViTImageProcessor, AutoTokenizer
from PIL import Image
import io

# Define a simple artist style mapping (can be expanded)
artist_styles = {
    "van_gogh": "with swirling brushstrokes and vibrant colors like Van Gogh",
    "monet": "in the style of Monet, with soft, impressionistic light",
    "picasso": "with cubist elements, like a Picasso painting",
    "warhol": "in the style of Andy Warhol, with bold, pop art colors"
}

# Load pre-trained image captioning model and processor
model = VisionEncoderDecoderModel.from_pretrained("nlpconnect/vit-gpt2-image-captioning")
feature_extractor = ViTImageProcessor.from_pretrained("nlpconnect/vit-gpt2-image-captioning")
tokenizer = AutoTokenizer.from_pretrained("nlpconnect/vit-gpt2-image-captioning")

model.eval()

# Set device (GPU if available)
device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
model.to(device)

# Synthetic image data (replace with actual image loading if needed)
# Create a dummy image (64x64, all white)
def create_dummy_image(width=64, height=64):
    dummy_data = (255 * torch.ones((height, width, 3))).byte().numpy()
    return Image.fromarray(dummy_data)

image = create_dummy_image()

# Function to generate a styled caption
def generate_styled_caption(image, artist_style="van_gogh"):
    """Generates an image caption with a specific artistic style."""

    pixel_values = feature_extractor(images=[image], return_tensors="pt").pixel_values
    pixel_values = pixel_values.to(device)

    max_length = 16
    num_beams = 4
    gen_kwargs = {"max_length": max_length, "num_beams": num_beams}

    output_ids = model.generate(pixel_values, **gen_kwargs)

    caption = tokenizer.decode(output_ids[0], skip_special_tokens=True)

    # Inject the artistic style into the caption
    if artist_style in artist_styles:
        styled_caption = f"{caption} {artist_styles[artist_style]}."
    else:
        styled_caption = caption

    return styled_caption

# Example usage
artist_style = "van_gogh"
styled_caption = generate_styled_caption(image, artist_style)
print(f"Styled Caption ({artist_style}): {styled_caption}")

artist_style = "monet"
styled_caption = generate_styled_caption(image, artist_style)
print(f"Styled Caption ({artist_style}): {styled_caption}")

artist_style = "picasso"
styled_caption = generate_styled_caption(image, artist_style)
print(f"Styled Caption ({artist_style}): {styled_caption}")

artist_style = "warhol"
styled_caption = generate_styled_caption(image, artist_style)
print(f"Styled Caption ({artist_style}): {styled_caption}")