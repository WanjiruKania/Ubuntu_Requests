import os
import requests
from urllib.parse import urlparse
from datetime import datetime

def fetch_image():
    print("=== Ubuntu Requests: Image Fetcher ===")
    image_url = input("Enter the image URL: ").strip()

    # Directory for storing fetched images
    directory = "Fetched_Images"
    os.makedirs(directory, exist_ok=True)  # Create directory if not existing

    try:
        # Try to get the image from the URL
        print("\nConnecting to the web community...")
        response = requests.get(image_url, timeout=10)

        # Raise HTTPError if not 200 OK
        response.raise_for_status()

        # Extract filename from URL or generate one
        parsed_url = urlparse(image_url)
        filename = os.path.basename(parsed_url.path)

        if not filename or '.' not in filename:
            # If no valid filename, generate one with timestamp
            filename = f"image_{datetime.now().strftime('%Y%m%d_%H%M%S')}.jpg"

        filepath = os.path.join(directory, filename)

        # Save image in binary mode
        with open(filepath, "wb") as file:
            file.write(response.content)

        print(f"\n Image successfully fetched and saved as: {filepath}")

    except requests.exceptions.MissingSchema:
        print("\n Invalid URL. Please ensure you entered a valid web link.")
    except requests.exceptions.ConnectionError:
        print("\n Connection failed. Please check your internet connection.")
    except requests.exceptions.Timeout:
        print("\n Request timed out. Try again later.")
    except requests.exceptions.HTTPError as http_err:
        print(f"\n HTTP error occurred: {http_err}")
    except Exception as err:
        print(f"\n An unexpected error occurred: {err}")
    finally:
        print("\n Thank you for connecting with the web community — Ubuntu in action!")

if __name__ == "__main__":
    fetch_image()

