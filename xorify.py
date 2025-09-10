
import streamlit as st
import qrcode
from io import BytesIO
import base64

# XOR Cipher Functions
def xor_cipher(message: str, key: int) -> str:
    key_str = str(key)
    return ''.join(chr(ord(char) ^ ord(key_str[i % len(key_str)])) for i, char in enumerate(message))

def encrypt(message: str, key_range: int) -> str:
    if not message.strip():
        raise ValueError("Text cannot be empty")
    result = message
    for i in range(1, key_range + 1):
        result = xor_cipher(result, i)
    return result

def decrypt(encrypted: str, key_range: int) -> str:
    result = encrypted
    for i in range(key_range, 0, -1):
        result = xor_cipher(result, i)
    return result

def generate_qr_code(text: str) -> str:
    qr = qrcode.QRCode(version=1, box_size=10, border=4)
    qr.add_data(text)
    qr.make(fit=True)
    img = qr.make_image(fill_color="black", back_color="white")
    buffer = BytesIO()
    img.save(buffer, format="PNG")
    return base64.b64encode(buffer.getvalue()).decode("utf-8")

# Streamlit UI
st.set_page_config(page_title="Xorify", layout="centered")
st.title("Xorify - Simple Encryption")
st.markdown(
    "**Warning**: This uses a basic XOR cipher for fun and learning. "
    "It is NOT secure for real data."
)

tab1, tab2 = st.tabs(["Text Encryption", "File Encryption"])

# Text Encryption/Decryption Section
with tab1:
    st.header("Text Encryption/Decryption")
    text = st.text_area("Enter Text", height=100, placeholder="Type your message here", key="text_input")
    key_range = st.number_input("Key Range", min_value=1, step=1, value=1, key="text_key")
    col1, col2, col3 = st.columns(3)

    if "text_result" not in st.session_state:
        st.session_state.text_result = ""
        st.session_state.is_encrypted = False

    with col1:
        if st.button("Encrypt", key="text_encrypt"):
            if text and key_range > 0:
                try:
                    with st.spinner("Encrypting..."):
                        st.session_state.text_result = encrypt(text, key_range)
                        st.session_state.is_encrypted = True
                except ValueError as e:
                    st.error(str(e))
            else:
                st.error("Please enter text and a positive key range.")

    with col2:
        if st.button("Decrypt", key="text_decrypt"):
            if text and key_range > 0:
                try:
                    with st.spinner("Decrypting..."):
                        st.session_state.text_result = decrypt(text, key_range)
                        st.session_state.is_encrypted = False
                except ValueError as e:
                    st.error(str(e))
            else:
                st.error("Please enter text and a positive key range.")

    with col3:
        if st.button("Clear", key="text_clear"):
            st.session_state.text_result = ""
            st.session_state.is_encrypted = False

    if st.session_state.text_result:
        st.markdown(f"**{'Encrypted' if st.session_state.is_encrypted else 'Decrypted'} Result**:")
        st.code(st.session_state.text_result, language="text")
        st.download_button(
            label="Download Result",
            data=st.session_state.text_result,
            file_name="encrypted.txt" if st.session_state.is_encrypted else "decrypted.txt",
            mime="text/plain",
            key="text_download"
        )
        if not st.session_state.is_encrypted:
            with st.spinner("Generating QR Code..."):
                qr_base64 = generate_qr_code(st.session_state.text_result)
                st.image(f"data:image/png;base64,{qr_base64}", caption="QR Code", width=150)
                st.download_button(
                    label="Download QR Code",
                    data=base64.b64decode(qr_base64),
                    file_name="qr_code.png",
                    mime="image/png",
                    key="qr_download"
                )

# File Encryption/Decryption Section
with tab2:
    st.header("File Encryption/Decryption")
    uploaded_file = st.file_uploader("Upload Text File", type=["txt"], key="file_input")
    key_range = st.number_input("Key Range", min_value=1, step=1, value=1, key="file_key")
    col1, col2 = st.columns(2)

    with col1:
        if st.button("Encrypt File", key="file_encrypt"):
            if uploaded_file and key_range > 0:
                with st.spinner("Encrypting file..."):
                    content = uploaded_file.read().decode("utf-8")
                    if len(content) > 10 * 1024 * 1024:  # 10MB limit
                        st.error("File size exceeds 10MB")
                    else:
                        try:
                            encrypted = encrypt(content, key_range)
                            st.download_button(
                                label="Download Encrypted File",
                                data=encrypted.encode("utf-8"),
                                file_name="encrypted_file.txt",
                                mime="text/plain",
                                key="file_encrypt_download"
                            )
                        except ValueError as e:
                            st.error(str(e))
            else:
                st.error("Please upload a file and enter a positive key range.")

    with col2:
        if st.button("Decrypt File", key="file_decrypt"):
            if uploaded_file and key_range > 0:
                with st.spinner("Decrypting file..."):
                    content = uploaded_file.read().decode("utf-8")
                    if len(content) > 10 * 1024 * 1024:  # 10MB limit
                        st.error("File size exceeds 10MB")
                    else:
                        try:
                            decrypted = decrypt(content, key_range)
                            st.download_button(
                                label="Download Decrypted File",
                                data=decrypted.encode("utf-8"),
                                file_name="decrypted_file.txt",
                                mime="text/plain",
                                key="file_decrypt_download"
                            )
                        except ValueError as e:
                            st.error(str(e))
            else:
                st.error("Please upload a file and enter a positive key range.")
