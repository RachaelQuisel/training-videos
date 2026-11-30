import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import align_narration
import build_slides
import verify


def test_norm_keeps_words_with_accents_whole():
    assert align_narration.norm("Toca la casilla del baño. ¿Terminaste?") == [
        "toca", "la", "casilla", "del", "bano", "terminaste"]


def test_english_narration_uses_the_english_model():
    assert align_narration.whisper_model("en") == "base.en"
    assert verify.whisper_model("en") == "base.en"


def test_other_languages_use_the_multilingual_model():
    assert align_narration.whisper_model("es") == "small"
    assert verify.whisper_model("es") == "small"


def test_highlight_wraps_the_whole_box_with_padding():
    S, OX = build_slides.SCALE, build_slides.OX
    x0, y0, x1, y1 = build_slides.highlight_rect({"x": 400, "y": 200, "width": 300, "height": 100})
    assert (x0, y0) == (OX + 390 * S, 190 * S)
    assert (x1, y1) == (OX + 710 * S, 310 * S)


def test_highlight_stays_on_the_screenshot():
    S, OX, W, H = build_slides.SCALE, build_slides.OX, build_slides.W, build_slides.H
    x0, y0, x1, y1 = build_slides.highlight_rect({"x": -20, "y": 650, "width": 1400, "height": 200})
    assert x0 >= OX + 5
    assert x1 <= OX + W * S - 5
    assert y1 <= H * S - 5


def test_short_caption_keeps_the_full_size():
    size, lines, _ = build_slides.caption_layout("Tap Sign me up.")
    assert size == 24 and lines == ["Tap Sign me up."]


def test_long_caption_wraps_to_three_smaller_lines():
    size, lines, _ = build_slides.caption_layout(" ".join(["palabra"] * 26))
    assert size == 21 and len(lines) == 3
