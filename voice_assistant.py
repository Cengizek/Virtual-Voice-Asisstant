import os
from dotenv import load_dotenv

from elevenlabs.client import ElevenLabs
from elevenlabs.conversational_ai.conversation import Conversation
from elevenlabs.conversational_ai.default_audio_interface import DefaultAudioInterface

# Load env
load_dotenv()
AGENT_ID = os.getenv("AGENT_ID")
API_KEY = os.getenv("API_KEY")

if not API_KEY or not AGENT_ID:
    raise ValueError("AGENT_ID veya API_KEY eksik!")

client = ElevenLabs(api_key=API_KEY)

conversation = Conversation(
    client=client,
    agent_id=AGENT_ID,
    requires_auth=True,
    audio_interface=DefaultAudioInterface(),
    # callbacks etc. gerekirse ekle
)

print("🎤 Voice assistant starting... Speak into your microphone.")
conversation.start_session()
