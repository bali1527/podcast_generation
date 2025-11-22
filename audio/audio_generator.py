import os
import re
from elevenlabs import ElevenLabs


VOICE_1_ID = "nPczCjzI2devNBz1zQrb"  # Brain - Speaker 1
VOICE_2_ID = "CwhRBWXzGAHq8TQ4Fs17"  # Domi - Speaker 2

# Output directory
OUTPUT_DIR = "output_audio"
os.makedirs(OUTPUT_DIR, exist_ok=True)

def _detect_speaker_and_text(line):
    """
    Identify the speaker and clean the dialogue line.
    Returns (speaker_label, text) or (None, text) if no label found.
    """
    label_map = {
        'person 1': 'person1',
        'person 2': 'person2',
        'professor': 'person1',
        'teacher': 'person1',
        'student': 'person2',
        'p1': 'person1',
        'p2': 'person2',
        'host': 'person1',
        'guest': 'person2',
        'interviewer': 'person1',
        'interviewee': 'person2'
    }

    s = line.strip().replace("*", "")
    match = re.match(r"^\s*([A-Za-z0-9 ()]{1,40})\s*[:\-]\s*(.+)$", s)
    if match:
        raw_label = re.sub(r"\(.*\)", "", match.group(1).strip().lower())
        text = match.group(2).strip()
        mapped = label_map.get(raw_label)
        return (mapped, text)
    return (None, s)


def generate_audio(conversation_text, eleven_key=None, voice1_id=VOICE_1_ID, voice2_id=VOICE_2_ID):
    """
    Convert a two-person conversation into a single podcast-style MP3 file directly (no temp clips).
    """
    api_key = eleven_key or os.getenv("ELEVENLABS_API_KEY")
    if not api_key:
        raise ValueError("Missing ElevenLabs API key. Set ELEVENLABS_API_KEY in your .env file.")

    client = ElevenLabs(api_key=api_key)
    lines = [line for line in conversation_text.splitlines() if line.strip()]
    parsed_lines = [_detect_speaker_and_text(line) for line in lines]

    final_output = os.path.join(OUTPUT_DIR, "final_podcast.mp3")

    print(f"Generating {len(parsed_lines)} lines directly into → {final_output}")

    # Open the final file once
    with open(final_output, "wb") as outfile:
        total_size = 0

        for i, (speaker, text) in enumerate(parsed_lines):
            if not text:
                continue

            # Alternate speakers if labels not found
            voice_id = voice1_id if (speaker == "person1" or (speaker is None and i % 2 == 0)) else voice2_id

            print(f"Line {i+1}: {text[:60]}...")

            try:
                audio_stream = client.text_to_speech.convert(
                    voice_id=voice_id,
                    model_id="eleven_multilingual_v2",
                    text=text,
                    output_format="mp3_44100_128"
                )

                audio_bytes = b"".join(audio_stream)
                outfile.write(audio_bytes)
                total_size += len(audio_bytes)

            except Exception as e:
                print(f"Error generating line {i+1}: {e}")

    print(f"Podcast created successfully → {final_output}")
    print(f"Total size: {total_size:,} bytes")

    return final_output



