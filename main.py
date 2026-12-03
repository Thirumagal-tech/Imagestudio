import streamlit as st
import cv2
import numpy as np

st.title("Image Studio Using AI")

uploaded_file = st.file_uploader(
    "Upload an Image",
    type=["jpg", "jpeg", "png"]
)

if uploaded_file is not None:

    image_bytes = np.asarray(
        bytearray(uploaded_file.read()),
        dtype=np.uint8
    )

    image = cv2.imdecode(image_bytes, cv2.IMREAD_COLOR)
    image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

    st.subheader("Original Image")
    st.image(
        image_rgb,
        caption="Uploaded Image",
        use_container_width=True
    )

    option = st.selectbox(
        "Choose an Image Processing Filter",
        ["original", "greyscale", "blur", "sharpen"]
    )

    if option == "greyscale":
        processed = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    elif option == "blur":
        processed = cv2.GaussianBlur(image, (15, 15), 0)

    elif option == "sharpen":
        kernel = np.array([
            [0, -1, 0],
            [-1, 5, -1],
            [0, -1, 0]
        ])

        processed = cv2.filter2D(image, -1, kernel)

    else:
        processed = image

    if len(processed.shape) == 3:
        processed_display = cv2.cvtColor(
            processed,
            cv2.COLOR_BGR2RGB
        )
    else:
        processed_display = processed

    st.subheader("Processed Image")
    st.image(
        processed_display,
        caption=f"{option.title()} Image",
        use_container_width=True
    )
    st.subheader("Original Image vs processed Image")
    col1, col2 = st.columns(2)
    