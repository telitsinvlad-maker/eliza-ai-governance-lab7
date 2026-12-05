"""Mask contact details before passing a message to the chatbot."""

import re

_EMAIL = re.compile(r"(?<![\w.+-])[\w.!#$%&'*+/=?^_`{|}~-]+@(?:[\w-]+\.)+[A-Za-z]{2,}(?![\w@-])")
_PHONE = re.compile(
    r"(?<![\w+])(?:\+?\d[\d .()-]{5,}\d|\(\d{2,4}\)[\d .()-]{5,}\d)(?!\w)"
)


def _mask_phone(match: re.Match[str]) -> str:
    candidate = match.group()
    digits = sum(character.isdigit() for character in candidate)
    return "[PHONE]" if 7 <= digits <= 15 else candidate


def mask_pii(text: str) -> str:
    return _PHONE.sub(_mask_phone, _EMAIL.sub("[EMAIL]", text))
