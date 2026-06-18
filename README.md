# 🎨 Imagification – Image Generation Chatbot

## Overview

Imagification is a Streamlit-based Image Generation Chatbot that transforms text prompts into AI-generated artwork using a text-to-image generation model.

Users can enter a prompt, choose an artistic style, and generate unique AI-created images directly within the web application. The project demonstrates the integration of Generative AI APIs with a user-friendly frontend while following best practices such as environment variable management and modular project structure.

---
## 🌐 Live Demo

Streamlit app Deployment:

```
https://imagegenerationchatbot-tbycgpzk9p8369v9vverwg.streamlit.app/
```

## Features

* 🎨 AI-powered text-to-image generation
* 🎭 Multiple artistic styles

  * Realistic
  * Anime
  * Cyberpunk
  * Fantasy
  * Sketch
* 📝 Style-conditioned prompt engineering
* 🖼️ Generated image display
* 📜 Prompt history tracking
* ⬇️ Download generated images
* 🖼️ Gallery view of generated artwork
* 🔒 Secure API key management using environment variables
* ✨ Responsive and modern Streamlit interface

---

## Project Structure

```text
image_generation_chatbot/
│
├── app.py
│
├── api/
│   └── image_generator.py
│
├── prompts/
│   └── styles.py
│
├── .env
├── requirements.txt
├── README.md
└── .gitignore
```

---

## How It Works

1. User enters a text prompt.
2. User selects an artistic style.
3. The application enhances the prompt using style-specific modifiers.
4. The prompt is sent to the image generation API.
5. The API generates an image.
6. The generated image is displayed in the Streamlit application.
7. Users can download the image or view it in the gallery.

---

## Technologies Used

* Python
* Streamlit
* Hugging Face Inference API
* Requests
* Python-dotenv

---

## Known Limitation

The application relies on a third-party image generation API. During periods of high demand, image generation may be slower than usual, and free-tier API limits may restrict the number of images that can be generated.

---

## 📸 Screenshot

<img width="1600" height="1000" alt="image" src="https://github.com/user-attachments/assets/de642453-82df-4d84-a88a-f5acc5e4d518" />
<img width="1600" height="1000" alt="image" src="https://github.com/user-attachments/assets/50b6cfc6-1152-4cd2-b273-c4887ed9294f" />
<img width="1600" height="1000" alt="image" src="https://github.com/user-attachments/assets/a0087bb9-a351-436b-a19c-3f98457886d4" />
<img width="1600" height="1000" alt="image" src="https://github.com/user-attachments/assets/8f7b52e1-5153-46ca-9356-74c334d16e48" />
---

## Author

Sarah Sharma

Built as part of a Generative AI and Streamlit learning project.
