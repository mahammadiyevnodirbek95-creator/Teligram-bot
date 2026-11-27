"""3-agent: Gemini Nano Banana orqali kanal uslubidagi infografik rasm yaratadi."""
import os

from agents import gemini

SAMPLE = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data", "style_sample.png")


def make_image(headline: str, points: list[str]) -> bytes:
    pts = "\n".join(f'- "{p}"' for p in points[:3])
    prompt = f"""Create a 16:9 Telegram post infographic in EXACTLY the visual style of the attached
reference image: bright glossy blue and gold palette, a dark-blue rounded banner at the top with
gold trim, large bold white/gold headline text, glassy rounded info cards with icons,
soft clouds and light rays, a golden wave at the bottom. Clean, professional, high detail.

Theme: tips for using the Claude AI assistant (show a friendly abstract AI/chat assistant icon,
a laptop or phone with a chat window, sparkles). Do NOT copy the weather content.

Text on the image must be in Uzbek Latin, spelled exactly as given, nothing else:
Headline banner: "{headline.upper()}"
Three info cards:
{pts}
Small label in the corner: "Claude maslahatlar"
"""
    ref = open(SAMPLE, "rb").read() if os.path.exists(SAMPLE) else None
    return gemini.image(prompt, reference_png=ref)
