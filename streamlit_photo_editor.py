import streamlit as st
from PIL import Image, ImageFilter, ImageEnhance, ImageOps
import numpy as np
import cv2
import io

st.set_page_config(
    page_title="Professional Photo Editor",
    page_icon="📸",
    layout="wide"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        text-align: center;
        color: #ff6b6b;
        font-size: 3rem;
        margin-bottom: 2rem;
    }
    .stButton > button {
        width: 100%;
        margin: 2px 0;
    }
    .filter-section {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 10px;
        margin: 1rem 0;
    }
</style>
""", unsafe_allow_html=True)

def apply_filter(image, filter_type, intensity=1.0):
    """Apply various filters to the image"""
    if filter_type == "Blur":
        return image.filter(ImageFilter.GaussianBlur(radius=intensity))
    elif filter_type == "Sharpen":
        return image.filter(ImageFilter.SHARPEN)
    elif filter_type == "Edge Detection":
        return image.filter(ImageFilter.FIND_EDGES)
    elif filter_type == "Emboss":
        return image.filter(ImageFilter.EMBOSS)
    elif filter_type == "Grayscale":
        return image.convert('L').convert('RGB')
    elif filter_type == "Sepia":
        img_array = np.array(image)
        sepia_filter = np.array([[0.393, 0.769, 0.189],
                               [0.349, 0.686, 0.168],
                               [0.272, 0.534, 0.131]])
        sepia_img = img_array.dot(sepia_filter.T)
        sepia_img = np.clip(sepia_img, 0, 255).astype(np.uint8)
        return Image.fromarray(sepia_img)
    elif filter_type == "Invert":
        return ImageOps.invert(image.convert('RGB'))
    elif filter_type == "Posterize":
        return ImageOps.posterize(image, 4)
    elif filter_type == "Vintage":
        # Vintage effect
        enhancer = ImageEnhance.Color(image)
        img = enhancer.enhance(0.7)
        img_array = np.array(img)
        sepia_filter = np.array([[0.393, 0.769, 0.189],
                               [0.349, 0.686, 0.168],
                               [0.272, 0.534, 0.131]])
        sepia_img = img_array.dot(sepia_filter.T)
        sepia_img = np.clip(sepia_img, 0, 255).astype(np.uint8)
        return Image.fromarray(sepia_img)
    return image

def main():
    st.markdown('<h1 class="main-header">📸 Professional Photo Editor Pro</h1>', unsafe_allow_html=True)
    
    # Initialize session state
    if 'original_image' not in st.session_state:
        st.session_state.original_image = None
    if 'current_image' not in st.session_state:
        st.session_state.current_image = None
    if 'history' not in st.session_state:
        st.session_state.history = []
    
    # Sidebar for tools
    with st.sidebar:
        st.header("🛠️ Tools & Filters")
        
        # File upload
        uploaded_file = st.file_uploader(
            "Upload Image", 
            type=['png', 'jpg', 'jpeg', 'bmp', 'tiff'],
            help="Drag and drop or click to upload"
        )
        
        if uploaded_file:
            image = Image.open(uploaded_file)
            st.session_state.original_image = image
            st.session_state.current_image = image.copy()
            st.session_state.history = [image.copy()]
        
        if st.session_state.current_image:
            st.success("✅ Image loaded successfully!")
            
            # Reset button
            if st.button("🔄 Reset to Original"):
                st.session_state.current_image = st.session_state.original_image.copy()
                st.rerun()
            
            st.divider()
            
            # Basic adjustments
            st.subheader("⚙️ Adjustments")
            
            brightness = st.slider("☀️ Brightness", 0.1, 3.0, 1.0, 0.1)
            contrast = st.slider("🌓 Contrast", 0.1, 3.0, 1.0, 0.1)
            saturation = st.slider("🎨 Saturation", 0.0, 3.0, 1.0, 0.1)
            
            # Apply adjustments
            if st.button("Apply Adjustments"):
                img = st.session_state.original_image.copy()
                
                if brightness != 1.0:
                    enhancer = ImageEnhance.Brightness(img)
                    img = enhancer.enhance(brightness)
                
                if contrast != 1.0:
                    enhancer = ImageEnhance.Contrast(img)
                    img = enhancer.enhance(contrast)
                
                if saturation != 1.0:
                    enhancer = ImageEnhance.Color(img)
                    img = enhancer.enhance(saturation)
                
                st.session_state.current_image = img
                st.session_state.history.append(img.copy())
                st.rerun()
            
            st.divider()
            
            # Filters
            st.subheader("🎭 Filters")
            
            col1, col2 = st.columns(2)
            
            with col1:
                if st.button("🌫️ Blur"):
                    st.session_state.current_image = apply_filter(st.session_state.current_image, "Blur", 2)
                    st.rerun()
                
                if st.button("🔍 Edge Detect"):
                    st.session_state.current_image = apply_filter(st.session_state.current_image, "Edge Detection")
                    st.rerun()
                
                if st.button("⚫ Grayscale"):
                    st.session_state.current_image = apply_filter(st.session_state.current_image, "Grayscale")
                    st.rerun()
                
                if st.button("🔄 Invert"):
                    st.session_state.current_image = apply_filter(st.session_state.current_image, "Invert")
                    st.rerun()
            
            with col2:
                if st.button("✨ Sharpen"):
                    st.session_state.current_image = apply_filter(st.session_state.current_image, "Sharpen")
                    st.rerun()
                
                if st.button("🎭 Emboss"):
                    st.session_state.current_image = apply_filter(st.session_state.current_image, "Emboss")
                    st.rerun()
                
                if st.button("🟤 Sepia"):
                    st.session_state.current_image = apply_filter(st.session_state.current_image, "Sepia")
                    st.rerun()
                
                if st.button("📸 Vintage"):
                    st.session_state.current_image = apply_filter(st.session_state.current_image, "Vintage")
                    st.rerun()
            
            if st.button("🎨 Posterize"):
                st.session_state.current_image = apply_filter(st.session_state.current_image, "Posterize")
                st.rerun()
            
            st.divider()
            
            # Transform tools
            st.subheader("🔄 Transform")
            
            col1, col2 = st.columns(2)
            
            with col1:
                if st.button("↻ Rotate 90°"):
                    st.session_state.current_image = st.session_state.current_image.rotate(90, expand=True)
                    st.rerun()
                
                if st.button("↔️ Flip H"):
                    st.session_state.current_image = st.session_state.current_image.transpose(Image.FLIP_LEFT_RIGHT)
                    st.rerun()
            
            with col2:
                if st.button("↕️ Flip V"):
                    st.session_state.current_image = st.session_state.current_image.transpose(Image.FLIP_TOP_BOTTOM)
                    st.rerun()
            
            st.divider()
            
            # Resize
            st.subheader("📏 Resize")
            if st.session_state.current_image:
                current_w, current_h = st.session_state.current_image.size
                st.write(f"Current: {current_w} x {current_h}")
                
                new_width = st.number_input("Width", min_value=1, value=current_w, step=1)
                new_height = st.number_input("Height", min_value=1, value=current_h, step=1)
                
                if st.button("Apply Resize"):
                    st.session_state.current_image = st.session_state.current_image.resize((new_width, new_height), Image.Resampling.LANCZOS)
                    st.rerun()
    
    # Main content area
    if st.session_state.current_image:
        col1, col2 = st.columns([2, 1])
        
        with col1:
            st.subheader("🖼️ Image Preview")
            st.image(st.session_state.current_image, use_column_width=True)
            
            # Download button
            buf = io.BytesIO()
            st.session_state.current_image.save(buf, format='PNG')
            byte_im = buf.getvalue()
            
            st.download_button(
                label="💾 Download Edited Image",
                data=byte_im,
                file_name="edited_image.png",
                mime="image/png"
            )
        
        with col2:
            st.subheader("📊 Image Info")
            
            img = st.session_state.current_image
            st.write(f"**Dimensions:** {img.width} x {img.height}")
            st.write(f"**Mode:** {img.mode}")
            st.write(f"**Format:** {getattr(img, 'format', 'Unknown')}")
            
            # Color histogram
            if st.checkbox("Show Histogram"):
                img_array = np.array(img)
                
                if len(img_array.shape) == 3:
                    st.write("**Color Channels:**")
                    for i, color in enumerate(['Red', 'Green', 'Blue']):
                        channel_data = img_array[:,:,i]
                        st.write(f"{color}: Min={np.min(channel_data)}, Max={np.max(channel_data)}, Mean={np.mean(channel_data):.1f}")
                else:
                    st.write("**Grayscale:**")
                    st.write(f"Min={np.min(img_array)}, Max={np.max(img_array)}, Mean={np.mean(img_array):.1f}")
            
            # Quick presets
            st.subheader("⚡ Quick Presets")
            
            if st.button("🌅 Enhance Colors"):
                img = st.session_state.current_image
                enhancer = ImageEnhance.Color(img)
                img = enhancer.enhance(1.3)
                enhancer = ImageEnhance.Contrast(img)
                img = enhancer.enhance(1.1)
                st.session_state.current_image = img
                st.rerun()
            
            if st.button("🌙 Soft & Dreamy"):
                img = st.session_state.current_image
                img = img.filter(ImageFilter.GaussianBlur(radius=0.5))
                enhancer = ImageEnhance.Brightness(img)
                img = enhancer.enhance(1.1)
                st.session_state.current_image = img
                st.rerun()
            
            if st.button("🔥 High Contrast"):
                img = st.session_state.current_image
                enhancer = ImageEnhance.Contrast(img)
                img = enhancer.enhance(1.5)
                enhancer = ImageEnhance.Sharpness(img)
                img = enhancer.enhance(1.2)
                st.session_state.current_image = img
                st.rerun()
    
    else:
        # Welcome screen
        st.markdown("""
        <div style="text-align: center; padding: 3rem;">
            <h2>🎨 Welcome to Professional Photo Editor</h2>
            <p style="font-size: 1.2rem; color: #666;">
                Upload an image from the sidebar to get started!
            </p>
            <p>
                ✨ <strong>Features:</strong><br>
                • Advanced filters and effects<br>
                • Real-time adjustments<br>
                • Professional tools<br>
                • High-quality output<br>
                • Easy download
            </p>
        </div>
        """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()