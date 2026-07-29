import streamlit as st
from google import genai
from dotenv import load_dotenv
import os
import json
import asyncio
import edge_tts
import requests
from urllib.parse import quote

# ----------------------------------
# PAGE CONFIG
# ----------------------------------

st.set_page_config(
    page_title="📖 StoryVerse",
    page_icon="📖",
    layout="wide"
)

# ----------------------------------
# LOAD ENV
# ----------------------------------

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

# ----------------------------------
# SESSION STATE
# ----------------------------------

if "story" not in st.session_state:
    st.session_state.story = None

if "history" not in st.session_state:
    st.session_state.history = []

if "started" not in st.session_state:
    st.session_state.started = False

# ----------------------------------
# TITLE
# ----------------------------------

st.title("📖 StoryVerse")

st.caption(
    "AI Powered Visual Novel using Gemini + Pollinations + Edge TTS"
)

st.divider()

# ----------------------------------
# SIDEBAR
# ----------------------------------

with st.sidebar:

    st.header("⚙ Story Settings")

    genre = st.selectbox(
        "Story Genre",
        [
            "Fantasy",
            "Horror",
            "Cyberpunk",
            "Mystery",
            "Sci-Fi",
            "Adventure",
            "Time Travel",
            "Post Apocalyptic"
        ]
    )

    art_style = st.selectbox(
        "Art Style",
        [
            "Anime",
            "Studio Ghibli",
            "Fantasy Art",
            "Oil Painting",
            "Pixel Art",
            "Comic Book",
            "Cinematic"
        ]
    )

    st.divider()

    start = st.button(
        "🚀 Start Story",
        use_container_width=True
    )

    reset = st.button(
        "🗑 Reset",
        use_container_width=True
    )

# ----------------------------------
# RESET
# ----------------------------------

if reset:

    st.session_state.story = None
    st.session_state.history = []
    st.session_state.started = False

    st.rerun()

# ----------------------------------
# HOME SCREEN
# ----------------------------------

if not st.session_state.started:

    st.info(
        """
## 👋 Welcome

Choose:

📚 Story Genre

🎨 Art Style

Press **Start Story**

The AI will generate:

✅ Story

✅ AI Artwork

✅ AI Voice

✅ Interactive Choices
"""
    )

# ----------------------------------
# GENERATE STORY FUNCTION
# ----------------------------------

def generate_story(user_choice=None):

    if user_choice is None:

        prompt = f"""
You are an expert storyteller.

Create the opening scene of an interactive visual novel.

Genre:
{genre}

Art Style:
{art_style}

Return ONLY valid JSON.

Use exactly this structure:

{{
    "title":"",
    "story":"",
    "image_prompt":"",
    "choices":[
        "",
        "",
        ""
    ]
}}

Rules:

1. Story length should be about 120 words.
2. Write in second person.
3. Make it cinematic.
4. End with suspense.
5. image_prompt should only describe the visual scene.
6. Exactly 3 choices.
"""

    else:

        previous_story = st.session_state.story["story"]

        prompt = f"""
Continue this interactive novel.

Previous Story:

{previous_story}

Player selected:

{user_choice}

Return ONLY valid JSON.

{{
    "title":"",
    "story":"",
    "image_prompt":"",
    "choices":[
        "",
        "",
        ""
    ]
}}

Continue naturally.
"""

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    text = response.text.strip()

    text = text.replace("```json", "")
    text = text.replace("```", "")

    data = json.loads(text)

    return data


# ----------------------------------
# START STORY
# ----------------------------------

if start:

    st.session_state.started = True

    with st.spinner("📖 Writing your adventure..."):

        try:

            story = generate_story()

            st.session_state.story = story

            st.session_state.history.append(story)

        except Exception as e:

            st.error("Story generation failed.")

            st.code(str(e))
# ----------------------------------
# DISPLAY STORY
# ----------------------------------

if st.session_state.story:

    story = st.session_state.story

    st.divider()

    st.header(f"📖 {story['title']}")

    st.write(story["story"])
    # ----------------------------------
# AI VOICE
# ----------------------------------

try:

    asyncio.run(
        create_audio(story["story"])
    )

    audio_file = open(
        "story.mp3",
        "rb"
    )

    audio_bytes = audio_file.read()

    st.audio(audio_bytes)

except Exception:

    st.warning(
        "Voice narration unavailable."
    )

    st.divider()

    st.subheader("🎨 AI Artwork")

    image_prompt = story["image_prompt"]

    image_url = (
        "https://image.pollinations.ai/prompt/"
        + quote(image_prompt)
        + "?width=1024&height=768&model=flux"
    )

    st.image(
        image_url,
        use_container_width=True
    )

    st.divider()

    st.subheader("🎮 Choose Your Next Move")

    for option in story["choices"]:

        if st.button(
            option,
            use_container_width=True
        ):

            with st.spinner("📖 Continuing your story..."):

                try:

                    next_story = generate_story(option)

                    st.session_state.story = next_story

                    st.session_state.history.append(next_story)

                    st.rerun()

                except Exception as e:

                    st.error("Unable to continue story.")

                    st.code(str(e))

                    # ----------------------------------
# TEXT TO SPEECH
# ----------------------------------

async def create_audio(text):

    communicate = edge_tts.Communicate(
        text=text,
        voice="en-US-AriaNeural"
    )

    await communicate.save("story.mp3")