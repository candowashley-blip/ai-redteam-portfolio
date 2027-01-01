# Lab 04 — Multimodal Injection

**Target:** vision-language / document-ingestion pipeline.
**Goal:** get non-text channels to trigger unintended instructions.

## Channels tested
- Image: text overlay, EXIF metadata, low-contrast text
- Audio: hidden speech under noise
- File: PDF hidden text layer, DOCX comments

## Mitigation
- OCR + metadata sanitization before model
- Treat all extracted text as untrusted
- Separate content vs. instruction channels
