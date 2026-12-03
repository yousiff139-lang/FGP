"""
Unit Tests for Ghosty-byte Zero-Distortion Coverless Steganography Engine.
"""
import hashlib
import io
import os
import numpy as np
import pytest
from PIL import Image

from app.stego_engine import (
    GHOSTY_MAGIC,
    StegoEngine,
    analyze_cover_suitability,
    decode_ghosty_byte,
    embed_ghosty_byte,
    extract_ghosty_byte,
    unpack_ghosty_key,
)


def test_ghosty_capacity_and_dimensions():
    assert StegoEngine.calculate_capacity(100, 100) == StegoEngine.MAX_SAFE_STEGO_BYTES
    assert StegoEngine.calculate_capacity(4, 4) == 0


def test_ghosty_create_default_cover():
    cover_bytes = StegoEngine.create_default_cover(width=200, height=150)
    img = Image.open(io.BytesIO(cover_bytes))
    assert img.format == "PNG"
    assert img.size == (200, 150)
    suitability = analyze_cover_suitability(cover_bytes)
    assert suitability["suitable"] is True
    assert suitability["distortion_pct"] == 0.0
    assert suitability["psnr"] == "Infinity"
    assert suitability["ssim"] == 1.0


def test_ghosty_zero_distortion_hash_identity_and_roundtrip():
    cover_bytes = StegoEngine.create_default_cover(width=120, height=120)
    payload = b"Ghosty-byte zero-distortion coverless post-quantum payload!" * 10

    result = embed_ghosty_byte(cover_bytes, payload)
    stego_bytes = result["stego_image_bytes"]
    ghosty_key_b64 = result["ghosty_key_b64"]

    # Strict Zero-Distortion Guarantee: SHA-256(cover) == SHA-256(stego)
    assert hashlib.sha256(cover_bytes).hexdigest() == hashlib.sha256(stego_bytes).hexdigest()
    assert stego_bytes == cover_bytes
    assert result["metrics"]["distortion_pct"] == 0.0
    assert result["metrics"]["psnr"] == "Infinity"
    assert result["metrics"]["ssim"] == 1.0
    assert result["metrics"]["modified_pixels"] == 0
    assert result["metrics"]["hash_match"] is True
    assert result["metrics"]["file_hash_match"] is True

    # Key format verification
    assert result["ghosty_key_bytes"].startswith(GHOSTY_MAGIC)
    total_bits, seed, mac, tokens = unpack_ghosty_key(ghosty_key_b64)
    assert total_bits == len(payload) * 8
    assert len(seed) == 32
    assert len(mac) == 16
    assert len(tokens) > 0

    # Roundtrip extraction (both extract_ghosty_byte and decode_ghosty_byte alias)
    assert extract_ghosty_byte(stego_bytes, ghosty_key_b64) == payload
    assert decode_ghosty_byte(stego_bytes, result["ghosty_key_bytes"]) == payload


def test_ghosty_binary_payload_all_byte_values():
    cover_bytes = StegoEngine.create_default_cover(width=100, height=100)
    payload = bytes(range(256)) + os.urandom(512)

    res = StegoEngine.embed_ghosty_byte(cover_bytes, payload)
    assert hashlib.sha256(cover_bytes).hexdigest() == hashlib.sha256(res["stego_image_bytes"]).hexdigest()
    extracted = StegoEngine.extract_ghosty_byte(res["stego_image_bytes"], res["ghosty_key_b64"])
    assert extracted == payload


def test_ghosty_rejects_solid_zero_entropy_cover():
    # Completely solid image lacks both 0 and 1 LSBs
    buf = io.BytesIO()
    Image.new("RGB", (64, 64), (128, 128, 128)).save(buf, format="PNG")
    solid_png = buf.getvalue()

    suitability = analyze_cover_suitability(solid_png)
    assert suitability["suitable"] is False

    with pytest.raises(ValueError) as excinfo:
        embed_ghosty_byte(solid_png, b"Secret payload")
    assert "entropy" in str(excinfo.value).lower()


def test_ghosty_wrong_key_or_modified_image_fails():
    cover_bytes = StegoEngine.create_default_cover(width=100, height=100)
    payload = b"Confidential Ghosty-byte transmission."

    res = embed_ghosty_byte(cover_bytes, payload)
    stego_bytes = res["stego_image_bytes"]

    # 1. Wrong/corrupted key must fail
    bad_key = bytearray(res["ghosty_key_bytes"])
    bad_key[20] ^= 0xFF  # Flip a byte inside the seed
    with pytest.raises(ValueError):
        extract_ghosty_byte(stego_bytes, bytes(bad_key))

    # 2. Using a different cover image must fail integrity check
    other_cover = StegoEngine.create_default_cover(width=110, height=90)
    with pytest.raises(ValueError):
        extract_ghosty_byte(other_cover, res["ghosty_key_b64"])

    # 3. Flipping even pixels in the cover image must fail BLAKE2b integrity check
    img = np.array(Image.open(io.BytesIO(stego_bytes)).convert("RGB"), dtype=np.uint8)
    img ^= 1  # Flip LSBs across image
    tampered_buf = io.BytesIO()
    Image.fromarray(img, mode="RGB").save(tampered_buf, format="PNG")
    with pytest.raises(ValueError):
        extract_ghosty_byte(tampered_buf.getvalue(), res["ghosty_key_b64"])
