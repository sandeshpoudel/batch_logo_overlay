from PIL import Image
import os

# Paths
input_folder = "images"
output_folder = "output"
logo_top_left = "top_left.png"
logo_bottom_left = "bottom_left.png"
logo_bottom_right = "bottom_right.png"

# Load logos
logo_top_left = Image.open(logo_top_left).convert("RGBA")
logo_bottom_left = Image.open(logo_bottom_left).convert("RGBA")
logo_bottom_right = Image.open(logo_bottom_right).convert("RGBA")

# Optionally resize logos (adjust max width if needed)
# max_logo_width = 100
# def resize_logo(logo):
#     ratio = max_logo_width / logo.width
#     new_size = (max_logo_width, int(logo.height * ratio))
#     return logo.resize(new_size, Image.LANCZOS)

# logo_top_left = resize_logo(logo_top_left)
# logo_bottom_left = resize_logo(logo_bottom_left)
# logo_bottom_right = resize_logo(logo_bottom_right)

# Ensure output folder exists
os.makedirs(output_folder, exist_ok=True)

# Loop through images in input folder
for filename in os.listdir(input_folder):
    if filename.lower().endswith((".png", ".jpg", ".jpeg")):
        img_path = os.path.join(input_folder, filename)
        img = Image.open(img_path).convert("RGBA")

        # ✅ Force resize to 1080x1080
        if img.width != 1080 or img.height != 1080:
            img = img.resize((1080, 1080), Image.LANCZOS)
            print(f"ℹ️ Resized {filename} to 1080x1080")

        # Create editable layer
        editable = Image.new("RGBA", img.size, (0, 0, 0, 0))
        editable.paste(img, (0, 0))

        # Paste logos
        editable.paste(logo_top_left, (10, 10), logo_top_left)  # Top-left
        editable.paste(logo_bottom_left, (10, img.height - logo_bottom_left.height - 10), logo_bottom_left)  # Bottom-left
        editable.paste(logo_bottom_right, (img.width - logo_bottom_right.width - 10, img.height - logo_bottom_right.height - 10), logo_bottom_right)  # Bottom-right

        # Save output
        output_path = os.path.join(output_folder, filename)
        editable.convert("RGB").save(output_path, quality=95)

        print(f"✅ Processed {filename}")