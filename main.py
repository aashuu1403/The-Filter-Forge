import streamlit as st
from PIL import Image, ImageFilter, ImageEnhance, ImageOps
import io
from streamlit_image_comparison import image_comparison
# NEW: Import the background removal library
from rembg import remove

# Set the page configuration
st.set_page_config(
    layout="wide", 
    page_title="The Filter Forge", 
    page_icon="🎨",
    initial_sidebar_state="expanded"
)

# --- Custom CSS for Dark Theme and Colors ---
st.markdown("""
    <style>
        /* Target the main app container */
        [data-testid="stAppViewContainer"] {
            background-color: #000000; /* Exact Black Background */
        }
        
        /* Sidebar background color */
        [data-testid="stSidebar"] {
            background-color: #1E1E1E; /* Lighter shade for sidebar */
        }

        /* General text color for the app */
        body, p, .st-bo, .st-b3, li {
            color: #F2C6B8; /* New Pastel Peach from palette */
        }
        
        /* Headers and titles with a different pastel color */
        h1, h2, h3, h4, h5, h6 {
            color: #F2B8C6; /* New Pastel Pink from palette */
        }

        /* Specific text color for sidebar (to ensure consistency) */
        [data-testid="stSidebar"] p,
        [data-testid="stSidebar"] li {
             color: #F2C6B8;
        }
        
        /* Ensure the main content block has the correct background */
        .main .block-container {
             background-color: #000000;
             padding-top: 2rem; /* Added some padding back for spacing */
        }

    </style>
    """, unsafe_allow_html=True)

# --- Center the main title ---
# Color is now handled by the general CSS above, but we keep it for robustness
st.markdown("<h1 style='text-align: center; color: #F2B8C6;'>The Filter Forge 🎨</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; font-size: 14px; color: #F2C6B8;'>Upload an image or use your camera, then apply cool filters in the sidebar!</p>", unsafe_allow_html=True)


# --- Initialize session state ---
if 'picture_taken' not in st.session_state:
    st.session_state.picture_taken = False
if 'source_img' not in st.session_state:
    st.session_state.source_img = None

# --- Sidebar for Controls ---
with st.sidebar:
    # Add blank lines to create space at the top
    st.write("")
    st.write("")
    st.write("")
    st.write("")
    st.write("")
    st.write("")
    st.write("")
    st.write("")
    st.header("⚙️ Options")
    
    source_image_option = st.radio(
        "Choose image source:",
        ("Upload a file", "Use camera")
    )

    flip_image = st.checkbox("Flip Camera Horizontally (Un-mirror)")
    
    if source_image_option == "Upload a file":
        st.session_state.picture_taken = False

    st.subheader("Image Filters")
    filter_type = st.selectbox(
        "Select a filter",
        [
            "None", "Grayscale", "Blur", "Sharpen", "Find Edges", 
            "Enhance Contrast", "Enhance Brightness",
            # NEW: Add the AI background removal option
            "Remove Background"
        ]
    )
    
    if filter_type == "Enhance Contrast":
        contrast_level = st.slider("Contrast Level", 0.5, 2.0, 1.5)
    if filter_type == "Enhance Brightness":
        brightness_level = st.slider("Brightness Level", 0.5, 2.0, 1.2)

# --- Main App Area ---
if source_image_option == "Upload a file":
    uploaded_file = st.file_uploader(
        "Choose an image...", type=["jpg", "jpeg", "png"]
    )
    if uploaded_file:
        st.session_state.source_img = uploaded_file

elif source_image_option == "Use camera":
    if not st.session_state.picture_taken:
        left_col, mid_col, right_col = st.columns([1, 2, 1])
        with mid_col:
            camera_img = st.camera_input(
                "Center yourself and take a picture", 
                key="camera"
            )
        
        if camera_img:
            st.session_state.picture_taken = True
            st.session_state.source_img = camera_img
            st.rerun()
    else:
        if st.sidebar.button("Take Another Picture"):
            st.session_state.picture_taken = False
            st.session_state.source_img = None
            st.rerun()

# --- Display Area: Show images if a source exists ---
if st.session_state.source_img:
    img = Image.open(st.session_state.source_img)

    if flip_image:
        img = ImageOps.mirror(img)

    # --- Apply Selected Filter ---
    processed_img = img
    
    if filter_type == "Grayscale":
        processed_img = img.convert("L")
    elif filter_type == "Blur":
        processed_img = img.filter(ImageFilter.BLUR)
    elif filter_type == "Sharpen":
        processed_img = img.filter(ImageFilter.SHARPEN)
    elif filter_type == "Find Edges":
        processed_img = img.filter(ImageFilter.FIND_EDGES)
    elif filter_type == "Enhance Contrast":
        enhancer = ImageEnhance.Contrast(img)
        processed_img = enhancer.enhance(contrast_level)
    elif filter_type == "Enhance Brightness":
        enhancer = ImageEnhance.Brightness(img)
        processed_img = enhancer.enhance(brightness_level)
    # NEW: Add the logic for background removal
    elif filter_type == "Remove Background":
        with st.spinner('AI is removing the background... Please wait.'):
            processed_img = remove(img)


    # --- Use the image_comparison component ---
    st.markdown("<h4 style='text-align: center; font-weight: normal; color: #F2B8C6;'>Compare Original vs. Filtered</h4>", unsafe_allow_html=True)
    image_comparison(
        img1=img,
        img2=processed_img,
        label1="Original",
        label2=f"Filtered ({filter_type})",
        width=500,
        starting_position=50,
        show_labels=True,
    )
    
    # --- Download Button (now placed below the slider) ---
    st.write("") # Add a little space
    buf = io.BytesIO()
    processed_img.save(buf, format="PNG")
    byte_im = buf.getvalue()
    mime_type = "png"

    st.download_button(
        label="Download Processed Image",
        data=byte_im,
        file_name=f"processed_{filter_type.lower().replace(' ', '_')}.png",
        mime=f"image/{mime_type}"
    )

