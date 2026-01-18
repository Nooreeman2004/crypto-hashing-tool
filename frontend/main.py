import streamlit as st
import requests

# Base URL for the FastAPI backend
BACKEND_URL = "http://127.0.0.1:8000"

st.set_page_config(
    page_title="Cryptographic Hashing App",
    page_icon="🔐",
    layout="wide"
)

st.title("🔐 Cryptographic Hashing Application")
st.markdown("""
Welcome to the hashing application! This tool allows you to generate **SHA-256** and **MD5** hashes for any input text.
""")

st.divider()

# Create two columns for a clean layout
col1, col2 = st.columns([2, 1])

with col1:
    st.subheader("Input")
    input_text = st.text_area("Enter the text you want to hash:", height=150, placeholder="Type your text here...")

with col2:
    st.subheader("Configuration")
    algorithm = st.selectbox(
        "Choose Hashing Algorithm:",
        ("SHA-256", "MD5"),
        help="Select the algorithm to use for hashing your input text."
    )
    
    generate_btn = st.button("Generate Hash", use_container_width=True, type="primary")

st.divider()

if generate_btn:
    if not input_text:
        st.error("⚠️ Please enter some text to hash.")
    else:
        # Map algorithm name to endpoint
        endpoint = "sha256" if algorithm == "SHA-256" else "md5"
        full_url = f"{BACKEND_URL}/hash/{endpoint}"
        
        with st.spinner(f"Generating {algorithm} hash..."):
            try:
                # Prepare request payload
                payload = {"text": input_text}
                
                # Call the FastAPI backend
                response = requests.post(full_url, json=payload, timeout=10)
                
                if response.status_code == 200:
                    data = response.json()
                    st.success(f"Successfully generated {algorithm} hash!")
                    
                    # Display results in a clean way
                    st.subheader("Results")
                    st.info(f"**Original Text:**\n\n{data['original_text']}")
                    st.code(data['hash'], language="text")
                    
                    st.balloons()
                elif response.status_code == 422:
                    st.error("Validation Error: Please ensure your input text is not empty.")
                else:
                    st.error(f"Error from backend: {response.status_code} - {response.text}")
                    
            except requests.exceptions.ConnectionError:
                st.error("🔴 Could not connect to the backend. Is the FastAPI server running?")
            except Exception as e:
                st.error(f"An unexpected error occurred: {e}")

# Footer
st.markdown("---")
st.markdown(
    """
    <div style='text-align: center;'>
        <small>Built with FastAPI and Streamlit</small>
    </div>
    """,
    unsafe_allow_html=True
)
