"""
Armenian (Eastern) G2P module for misaki.

This is a thin re-export of the canonical implementation maintained at
src/g2p/hy.py in the kokoro-armenian project. The canonical module is
located by walking up from this file's path to the project root and
adding src/g2p to sys.path.

To install: this file ships inside the misaki-repo submodule, which is
installed editable via uv pip install -e ./src/tts/misaki-repo.

Public API:
    HYG2P  -- misaki-compatible G2P class returning (phonemes, None)
    ArmenianG2P  -- lower-level engine returning a phoneme string
"""
import os
import sys

# Resolve: misaki-repo/misaki/hy.py -> ../../src/g2p
_THIS_DIR = os.path.dirname(os.path.abspath(__file__))
_PROJECT_ROOT = os.path.normpath(os.path.join(_THIS_DIR, '..', '..', '..', '..'))
_CANONICAL_G2P = os.path.join(_PROJECT_ROOT, 'src', 'g2p')

if _CANONICAL_G2P not in sys.path:
    sys.path.insert(0, _CANONICAL_G2P)

# Re-export the canonical symbols
from hy import ArmenianG2P, HYG2P, CONSONANTS, VOWELS, PUNCTUATION  # noqa: E402,F401

__all__ = ['ArmenianG2P', 'HYG2P', 'CONSONANTS', 'VOWELS', 'PUNCTUATION']
