import streamlit as st
import base64
from PIL import Image, ImageEnhance
from streamlit_cropper import st_cropper
import google.generativeai as genai
st.set_page_config(
    page_title="AI Code Reviewer",
    page_icon="🤖",
    layout="wide"
)
import os
st.sidebar.markdown("### 🔑 Gemini API Key")

api_key = st.sidebar.text_input(
    "Enter API Key",
    type="password",
    placeholder="AIza..."
)
if api_key:
    genai.configure(api_key=api_key)
    model = genai.GenerativeModel("gemini-2.5-flash")
else:
    model = None
def set_background(uploaded_bg):
        encoded = base64.b64encode(uploaded_bg.getvalue()).decode()


        st.markdown(
         f"""
         <style>
         .stApp {{
            background-image: url("data:image/png;base64,{encoded}");
            background-size: contain;
            background-repeat: no-repeat;
            background-position: center;
            background-attachment: fixed;
        }}
        </style>
        """,
        unsafe_allow_html=True
    )
        st.sidebar.markdown("### 🖼 Background")
    
if "bg_applied" not in st.session_state:
    st.session_state.bg_applied = False
if "bg_bytes" not in st.session_state:
    st.session_state.bg_bytes = None

bg_image = st.sidebar.file_uploader(
    "Upload Background Image",
    type=["jpg", "jpeg", "png"]
)

if bg_image is not None and not st.session_state.bg_applied:

    image = Image.open(bg_image)

    st.subheader("✂ Crop Background Image")

    cropped_image = st_cropper(
        image,
        realtime_update=True,
        box_color="#4F46E5",
        aspect_ratio=(16, 9),
        return_type="image"
    )
    st.write(
    "Current Crop Size:",
    cropped_image.size
    )
    brightness = st.sidebar.slider(
        "☀️ Brightness",
         0.3,
         2.0,
         1.0,
         0.1
    )

    opacity = st.sidebar.slider(
         "🌫 Opacity",
         0.1,
         1.0,
         1.0,
         0.05
    )

    enhancer = ImageEnhance.Brightness(cropped_image)
    cropped_image = enhancer.enhance(brightness)

    st.sidebar.image(
        cropped_image,
        caption="Preview"
    )

    st.sidebar.write(
       "Crop Size:",
       cropped_image.size
    )
    st.image(
        cropped_image,
        caption="DEBUG CROPPED IMAGE",
        width=300
    )
    cropped_image = cropped_image.resize((1920, 1080))
    if st.sidebar.button(
        "✅ Apply Background",
        key="apply_bg"
    ):
        st.session_state.bg_applied = True

        import io
        buffer = io.BytesIO()
        cropped_image = cropped_image.convert("RGBA")

        alpha = int(255 * opacity)

        cropped_image.putalpha(alpha)
        cropped_image.save(
              buffer,
              format="PNG"
        )
        st.image(
            cropped_image,
             caption="IMAGE SAVED TO BACKGROUND"
        )
        buffer.seek(0)
        st.session_state.bg_bytes = buffer.getvalue()

        st.rerun()
if st.session_state.bg_applied:

    import io

    buffer = io.BytesIO(
        st.session_state.bg_bytes
    )

    set_background(buffer)

    st.sidebar.success(
        "Background Applied ✅"
    )

    if st.sidebar.button("🔄 Change Background"):
        st.session_state.bg_applied = False
        st.session_state.bg_bytes = None
        st.rerun()
theme = st.sidebar.radio(
    "🎨 Select Theme",
    ["🌙 Dark", "☀️ Light"]
)
if theme == "🌙 Dark":
    st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');

    .stApp {
        background-color: #0E1117;
        color: white;
        font-family: 'Inter', sans-serif;
    }
    [data-testid="stSidebar"] {
        background-color: #0E1117 !important;
    }
    [data-testid="stSidebar"] * {
          color: white !important;
    }
    h1, h2, h3 {
        font-weight: 700 !important;
        color: white !important;
    }

    label,
    p,
    span,
    div,
    small,
    button {
        color: white !important;
    }

    [data-testid="stFileUploader"] * {
        color: white !important;
    }

    [data-baseweb="select"] * {
        color: white !important;
    }
    </style>
    """, unsafe_allow_html=True)
else:
    st.markdown("""

    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');

    .stApp {
        background-color: #ffffff;
        color: #111827;
        font-family: 'Inter', sans-serif;
    }
    [data-testid="stSidebar"] * {
          color: black !important;
    }
    [data-testid="stSidebar"] {
         background-color: #ffffff !important;
    }
    h1, h2, h3 {
        font-weight: 700 !important;
        color: #111827 !important;
    }

    label, p, div {
        color: #111827 !important;
        font-weight: 500;
    }
    .stButton > button {
    font-weight: 700 !important;
    border-radius: 10px;
    color: yellow !important;
    }
    section[data-testid="stFileUploader"] label {
        color: #111827 !important;
        font-weight: 600 !important;
    }
    label,
    p,
    span,
    div,
    small,
    button {
        color: #111827 !important;
    }
    label[data-testid="stWidgetLabel"] {
    color: black !important;
    font-weight: 700 !important;
    }
    [data-baseweb="select"] span {
    color: white !important;
    }
    [data-baseweb="select"] div {
    color: white !important;
    }
 
    }
    [data-baseweb="stFileUploader"] {
    background-color: #1E1E1E !important;
    }
    
    /* Dropdown menu items */
    [role="option"] {
    color: white !important;
    }

    /* File uploader content */
    [data-testid="stFileUploader"] small,
    [data-testid="stFileUploader"] span,
    [data-testid="stFileUploader"] p {
    color: white !important;
    }
    /* Programming Language dropdown */
    [data-baseweb="select"] * {
    color: white !important;
    }

    /* Upload button */
    [data-testid="stFileUploader"] button {
    color: white !important;
    font-weight: 700 !important;
    }

    /* 200MB per file, PY, C, CPP, JAVA */
    [data-testid="stFileUploader"] small {
    color: white !important;
    }

    /* Paste your code here label */
    [data-testid="stTextArea"] label {
    color: white !important;
    font-weight: 600 !important;
    }

    /* Text area typing text */
    [data-testid="stTextArea"] textarea {
    color: white !important;
    }

    /* Review button */
    .stButton button {
    color: yellow !important;
    font-weight: 700 !important;
    }
    </style>
    """, unsafe_allow_html=True)

st.title("🤖 AI Code Reviewer")
st.markdown(
    "<h4 style='color:gray;'>AI-Powered Code Analysis & Bug Detection</h4>",
    unsafe_allow_html=True
)
st.caption("Upload or paste your code and get AI-powered feedback instantly.")
st.markdown("---")
language = st.selectbox(
    "Programming Language",
    ["Python", "C", "C++", "Java"]
)
uploaded_file = st.file_uploader(
    "Upload Code File (Optional)",
    type=["py", "c", "cpp", "java"]
)
code = st.text_area(
    "Paste your code here",
    height=300
)
uploaded_code = ""

if uploaded_file is not None:
    uploaded_code = uploaded_file.read().decode("utf-8")
    st.subheader("📂 Uploaded Code")
    st.code(uploaded_code)
if st.button("Review"):
    final_code = code
    if uploaded_file is not None:
      final_code = uploaded_code
    if code.strip() == "" and uploaded_file is None:
        st.warning("Please enter some code first!")
    else:
        if not api_key:
            st.error("⚠ Please enter your Gemini API Key in the sidebar.")
            st.stop()
        with st.spinner("Reviewing code..."):

            prompt = f"""
            You are an expert code reviewer.
            Programming Language: {language}
            Analyze this code and return your response in this format only:

            ## Bugs
            - ...

            ## Performance
            - ...

            ## Best Practices
            - ...
            ## Suggestions
            - ...
            ## Corrected Code
            - Provide an improved/fixed version of the code if needed.
            ## Rating
            X/10

            Keep the review short, professional and easy to read.

            Code:
            {final_code}
            """

            try:
              response = model.generate_content(prompt)

              st.subheader("Review Result")
              st.balloons()
              st.success("Review Completed ✅")
              st.metric("Lines of Code", len(final_code.splitlines()))
              st.markdown(response.text)
              st.download_button(
                 label="📄 Download Fixed Code",
                 data=response.text,
                 file_name="fixed_code.txt",
                 mime="text/plain"
)

            except Exception as e:
               st.error(f"Error: {e}")