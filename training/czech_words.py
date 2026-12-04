"""Orthographic word forms used in the Amy curriculum audit."""

import re
from unicodedata import normalize


def word_forms(text):
    return set(re.findall(r"[^\W\d_]+", normalize("NFC", text).casefold()))
