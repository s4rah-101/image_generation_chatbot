import streamlit as st
from api.image_generator import generate_image
import time

# ------------------------------------------------
# PAGE CONFIG
# ------------------------------------------------

st.set_page_config(
    page_title="Imagification",
    page_icon="🎨",
    layout="wide"
)
st.markdown("""
<style>

.stTextArea textarea {
    border-radius: 16px;
    border: 1px solid #4f46e5;
}

.stButton button {
    background: linear-gradient(
        90deg,
        #8B5CF6,
        #EC4899
    );
    color: white;
    border: none;
    border-radius: 15px;
    font-weight: bold;
}

.stButton button:hover {
    transform: translateY(-2px);
}

</style>
""", unsafe_allow_html=True)
# ------------------------------------------------
# CUSTOM CSS
# ------------------------------------------------

st.markdown("""
<style>

/* Radio Container */
div[role="radiogroup"] {
    gap: 10px;
}

/* Each radio option */
div[role="radiogroup"] label {
    background: rgba(255,255,255,0.05);
    border: 1px solid rgba(255,255,255,0.15);
    border-radius: 15px;
    padding: 12px 16px;
    transition: all 0.3s ease;
}

/* Hover */
div[role="radiogroup"] label:hover {
    border-color: #8B5CF6;
    transform: translateY(-2px);
}

/* Selected */
div[role="radiogroup"] label[data-baseweb="radio"] input:checked + div {
    color: #8B5CF6;
    font-weight: bold;
}

</style>
""", unsafe_allow_html=True)
st.markdown("""
<style>

/* Text Area */
.stTextArea textarea {
    border-radius: 15px;
}

/* Buttons */
.stButton > button {
    width: 100%;
    border-radius: 15px;
    font-weight: 600;
    transition: 0.3s;
}

.stButton > button:hover {
    transform: translateY(-2px);
}

/* Download Button */
.stDownloadButton > button {
    width: 100%;
    border-radius: 15px;
}

/* History Cards */
.prompt-card {
    padding: 15px;
    border-radius: 15px;
    border: 1px solid rgba(128,128,128,0.2);
    margin-bottom: 10px;
}

/* Hero */
.hero-title {
    text-align:center;
    font-size:64px;
    font-weight:800;

    background: linear-gradient(
        90deg,
        #8B5CF6,
        #EC4899
    );

    -webkit-background-clip:text;
    -webkit-text-fill-color:transparent;
}

.hero-subtitle {
    text-align:center;
    font-size:20px;
    opacity:0.7;
}

</style>
""", unsafe_allow_html=True)
# ------------------------------------------------
# STYLE PROMPTS
# ------------------------------------------------

STYLE_PROMPTS = {
    "📸 Realistic": "photorealistic, ultra detailed, cinematic lighting",
    "🎭 Anime": "anime style, vibrant colors, detailed artwork",
    "🌃 Cyberpunk": "cyberpunk aesthetic, neon lights, futuristic",
    "✨ Fantasy": "fantasy art, magical atmosphere",
    "✏️ Sketch": "pencil sketch, monochrome"
}

# ------------------------------------------------
# SESSION STATE
# ------------------------------------------------
import random

if "prompt_text" not in st.session_state:
    st.session_state.prompt_text = ""

random_prompts = [
    "Cyberpunk Mumbai at night",
    "Floating city above clouds",
    "Dragon library with magical books",
    "Robot chef cooking street food",
    "Ancient temple in space",
    "Underwater kingdom",
    "Futuristic Indian marketplace",
    "Flying trains over mountains"
]
if "history" not in st.session_state:
    st.session_state.history = []

if "gallery" not in st.session_state:
    st.session_state.gallery = []

if "selected_style" not in st.session_state:
    st.session_state.selected_style = "📸 Realistic"

# ------------------------------------------------
# HERO SECTION
# ------------------------------------------------

# ------------------------------------------------
# HERO SECTION
# ------------------------------------------------

st.markdown("""
<style>

.hero-title {
    text-align:center;
    font-size:64px;
    font-weight:800;

    background: linear-gradient(
        90deg,
        #8B5CF6,
        #EC4899
    );

    -webkit-background-clip:text;
    -webkit-text-fill-color:transparent;

    margin-bottom:0px;
}

.hero-subtitle {
    text-align:center;
    font-size:20px;
    opacity:0.7;
    margin-bottom:25px;
}

</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="hero-title">
✨ Imagification
</div>

<div class="hero-subtitle">
Transform ideas into breathtaking AI artwork
</div>
""", unsafe_allow_html=True)
st.markdown("---")

with st.sidebar:

    st.header("⚙️ Generation Settings")

    size = st.selectbox(
        "Image Size",
        [
            "512x512",
            "768x768",
            "1024x1024"
        ]
    )

    num_images = st.slider(
        "Number of Images",
        min_value=1,
        max_value=4,
        value=1
    )

    negative = st.text_input(
        "Negative Prompt"
    )
    
    st.markdown("---")

st.sidebar.markdown("""
### 🎯 Best Results

- Mention lighting
- Mention camera angle
- Mention colors
- Mention atmosphere
- Mention quality
""")

# ------------------------------------------------
# PROMPT SUGGESTIONS
# ------------------------------------------------

st.info(
    "💡 Floating city above clouds • 🤖 Robot chef • 🐉 Dragon library • 🌃 Cyberpunk Mumbai"
)

if st.button("🎲 Generate Random Prompt"):
    st.session_state.prompt_text = random.choice(random_prompts)
    st.rerun()
    
# ------------------------------------------------
# MAIN LAYOUT
# ------------------------------------------------

col1, col2 = st.columns([2,1])

with col1:

    prompt = st.text_area(
    "Describe your image",
    value=st.session_state.prompt_text,
    height=150,
    placeholder="A futuristic floating city above the clouds..."
)

st.markdown("### 🎨 Choose Style")

col1, col2, col3, col4, col5 = st.columns(5)

with col1:
    if st.button("📸 Realistic"):
        st.session_state.selected_style = "📸 Realistic"

with col2:
    if st.button("🎭 Anime"):
        st.session_state.selected_style = "🎭 Anime"

with col3:
    if st.button("🌃 Cyberpunk"):
        st.session_state.selected_style = "🌃 Cyberpunk"

with col4:
    if st.button("✨ Fantasy"):
        st.session_state.selected_style = "✨ Fantasy"

with col5:
    if st.button("✏️ Sketch"):
        st.session_state.selected_style = "✏️ Sketch"

style = st.session_state.selected_style

st.success(f"Selected Style: {style}")

# ------------------------------------------------
# GENERATE BUTTON
# ------------------------------------------------
generate = st.button(
    "🚀 Generate Artwork",
    use_container_width=True
)

if generate:

    if prompt.strip() == "":
        st.error("Please enter a prompt.")

    else:

        final_prompt = (
            f"{prompt}, "
            f"{STYLE_PROMPTS[style]}"
        )

        if negative:
            final_prompt += (
                f". Avoid: {negative}"
            )

        st.subheader("📝 Final Prompt")
        st.write(final_prompt)

        st.session_state.history.append(
            final_prompt
        )

        try:

            status = st.status(
                "🎨 Generating artwork...",
                expanded=True
            )

            status.write(
                "✨ Processing prompt"
            )

            generated_images = []

            for _ in range(num_images):

                status.write(
                    "🖌️ Creating image..."
                )

                image_bytes = generate_image(
                    final_prompt
                )

                generated_images.append(
                    image_bytes
                )

                st.session_state.gallery.append(
                    image_bytes
                )

            status.update(
                label="✅ Artwork Generated",
                state="complete"
            )

            st.markdown("---")

            st.subheader(
                "🖼️ Generated Artwork"
            )

            image_cols = st.columns(
                min(num_images, 2)
            )

            for idx, img in enumerate(
                generated_images
            ):

                with image_cols[
                    idx % len(image_cols)
                ]:

                    st.image(
                        img,
                        use_container_width=True
                    )

                    st.download_button(
                        f"⬇️ Download Image {idx+1}",
                        img,
                        file_name=f"imagification_{idx+1}.png"
                    )

        except Exception as e:

            st.error(
                f"API Error: {e}"
            )
# ------------------------------------------------
# GALLERY
# ------------------------------------------------

if st.session_state.gallery:

    st.markdown("---")

    st.subheader("🖼️ Gallery")

    cols = st.columns(3)

    for i, img in enumerate(
        st.session_state.gallery
    ):

        with cols[i % 3]:

            st.image(
                img,
                use_container_width=True
            )

# ------------------------------------------------
# HISTORY
# ------------------------------------------------

st.markdown("---")

with st.expander("🕒 Prompt History"):

    if st.session_state.history:

        for item in reversed(
            st.session_state.history
        ):

            st.markdown(
                f"""
                <div class="prompt-card">
                {item}
                </div>
                """,
                unsafe_allow_html=True
            )

    else:

        st.write(
            "No prompts generated yet."
        )

# ------------------------------------------------
# FOOTER
# ------------------------------------------------

st.markdown("---")

st.caption(
    "Built with ❤️ using Streamlit + Hugging Face API "
)