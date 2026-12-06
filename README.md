# Blinder's Kart — Voice-Assisted E-Commerce

An academic shopping-interface prototype exploring voice interaction through browser speech recognition and speech synthesis. The outer `project final` version is retained; the nested duplicate is excluded.

## Implementation

- HTML/CSS shopping, checkout, order and product pages based on a Bootstrap theme.
- JavaScript speech commands and spoken prompts, using browser speech APIs and AnyControl references.
- Simulated shopping flow rather than a live commerce backend.

## Local exploration

Run `python -m http.server 8000 --bind 127.0.0.1` in the repository and open `http://127.0.0.1:8000/index.html`. Speech recognition depends on browser support, microphone permission, and external dependencies; behavior is not verified. Do not enter real payment or personal data.

## Scope and attribution

The original Bootstrap E-Commerce Theme by Vincent Gabriel (2014) is MIT-licensed; see `LICENSE` and `UPSTREAM-THEME.md`. The license file is preserved for the original theme, not a new license declaration for every asset or modification. The ownership of other scripts, images and modifications requires confirmation before redistribution. This is not a validated accessibility-compliant product. No live checkout or accessibility evaluation is claimed. Some external scripts use HTTP or unpinned versions.

## Architecture

Top-level HTML pages represent product browsing, cart, checkout and order status. JavaScript includes browser speech interaction and a cart implementation; CSS and images provide the interface. The supplied theme is credited separately.

## Validation

Run `python tools/check_project.py` (Node.js optional for selected JavaScript syntax checks). Missing local references are reported as warnings. Browser speech, microphone behavior, keyboard accessibility and checkout remain unverified.

## Suggested demonstration

After asset rights are confirmed, record a short local browsing demonstration showing a recognized command, spoken feedback and a non-voice fallback. Do not claim accessibility compliance from this demonstration alone.
