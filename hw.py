import requests
from PIL import Image, ImageEnhance, ImageFilter
from io import BytesIO
from config import HF_API_KEY

def generate_image_from_text(prompt):
    # Hugging Face Stable Diffusion 3 Medium model
    API_URL = "https://router.huggingface.co/hf-inference/models/stabilityai/stable-diffusion-3-medium-diffusers"
    headers = {"Authorization": f"Bearer {HF_API_KEY}"}  # ✅ fixed space after Bearer
    payload = {"inputs": prompt}

    response = requests.post(API_URL, headers=headers, json=payload)
    if response.status_code == 200:
        image = Image.open(BytesIO(response.content))
        return image
    else:
        raise Exception(f"Request failed with status code {response.status_code}: {response.text}")
    

def post_process_image(image):
    print("\nChoose a post-processing effect:")
    print("1. 🌞 Bright Daylight")
    print("2. 🌙 Dark Night")
    print("3. ✨ Soft Focus (default)")
    choice = input("Enter 1, 2, or 3: ").strip()

    if choice == "1":
        # 🌞 Daylight effect — bright, high contrast, warm colors
        bright = ImageEnhance.Brightness(image).enhance(1.5)
        contrast = ImageEnhance.Contrast(bright).enhance(1.3)
        color = ImageEnhance.Color(contrast).enhance(1.4)
        final_image = color.filter(ImageFilter.GaussianBlur(radius=1))
        print("✅ Applied daylight effect")

    elif choice == "2":
        # 🌙 Dark-night effect — dim, cool tone, soft blur
        dark = ImageEnhance.Brightness(image).enhance(0.6)
        contrast = ImageEnhance.Contrast(dark).enhance(0.9)
        color = ImageEnhance.Color(contrast).enhance(0.8)
        final_image = color.filter(ImageFilter.GaussianBlur(radius=2))
        print("✅ Applied dark-night effect")

    else:
        # ✨ Default soft focus effect
        enhancer = ImageEnhance.Brightness(image)
        bright_image = enhancer.enhance(1.3)
        final_image = bright_image.filter(ImageFilter.GaussianBlur(radius=2))
        print("✅ Applied soft focus effect")

    return final_image


def main():
    print("🎨 Welcome to the Post-Processing Magic Workshop 🎨")
    print("This program generates an image from text and applies post-processing effects.")
    print("Type 'exit' to quit.\n")

    while True:
        user_input = input("Enter a description for the image (or 'exit' to quit):\n")
        if user_input.lower() == 'exit':
            print("Goodbye! 👋")
            break
        try:
            print("\n🧠 Generating image...")
            image = generate_image_from_text(user_input)

            print("✨ Applying post-processing effects...\n")
            processed_image = post_process_image(image)
            processed_image.show()

            save_option = input("Do you want to save the processed image? (yes/no): ").strip().lower()
            if save_option == 'yes':
                file_name = input("Enter a name for the image file (without extension): ").strip()
                processed_image.save(f"{file_name}.png")
                print(f"💾 Image saved as {file_name}.png\n")

            print("-" * 80 + "\n")

        except Exception as e:
            print(f"⚠️ An error occurred: {e}\n")
    
if __name__ == "__main__":
    main()
