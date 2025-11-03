import os
import requests

def download_image():
    image_url = input("Enter the image URL: ").strip()
    folder_name = "Fetched_Images"
    os.makedirs(folder_name, exist_ok=True)

    try:
        print("Fetching image, please wait...")
        response = requests.get(image_url, timeout=10)
        response.raise_for_status()

        filename = image_url.split("/")[-1]
        if not filename or "." not in filename:
            filename = "downloaded_image.jpg"

        save_path = os.path.join(folder_name, filename)
        with open(save_path, "wb") as f:
            f.write(response.content)

        print(f"Image downloaded successfully and saved as {save_path}")
    except requests.exceptions.RequestException as e:
        print("Sorry, there was a problem downloading the image.")
        print("Error:", e)

if __name__ == "__main__":
    download_image()
