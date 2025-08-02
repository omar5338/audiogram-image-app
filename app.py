
import streamlit as st
from process_audiogram import extract_thresholds_from_image
import tempfile
import os

st.title("Audiogram Summary with Gemini")
st.markdown("Upload an audiogram screenshot. We'll extract hearing thresholds and generate a clinical summary.")

uploaded_file = st.file_uploader("Upload Audiogram Image", type=["jpg", "jpeg", "png"])

if uploaded_file:
    st.image(uploaded_file, caption="Audiogram Image", use_column_width=True)

    with tempfile.NamedTemporaryFile(delete=False) as tmp_file:
        tmp_file.write(uploaded_file.read())
        tmp_path = tmp_file.name

    thresholds = extract_thresholds_from_image(tmp_path)

    st.subheader("Extracted Thresholds")

    left = thresholds["left"]
    right = thresholds["right"]

    st.write("### Left Ear (Blue)")
    for freq, db in left.items():
        st.slider(f"Left {freq} Hz", 0, 120, db, key=f"left_{freq}")

    st.write("### Right Ear (Red)")
    for freq, db in right.items():
        st.slider(f"Right {freq} Hz", 0, 120, db, key=f"right_{freq}")

    st.success("Thresholds extracted successfully (placeholder values). Gemini summary integration goes here.")
