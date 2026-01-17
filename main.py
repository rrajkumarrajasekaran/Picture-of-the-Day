import streamlit as st
import requests
from PIL import Image
from io import BytesIO

st.title("Bing Picture of the Day")
st.write("Be Mesmerised by the Nature's Wow-ness")

url = "https://bing.biturl.top/?resolution=1920x1080&format=image&index=random&mkt=en-IN"
request = requests.get(url, timeout=5)
image = Image.open(BytesIO(request.content))

st.image(image)

# binary_image_data = base64.b64decode(encoded_string)
#
# try:
#     # Create a BytesIO object from the binary data
#     image_bytes_io = io.BytesIO(binary_image_data)
#
#     # Open the image using Pillow
#     img = Image.open(image_bytes_io)
#     st.image(img)
#
# except Exception as e:
#     print(f"Error converting binary data to image: {e}")
