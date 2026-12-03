# ADR 0001: WhatsApp Web automation as the main messaging path

Date: 2026-12-03. Status: accepted.

## Decision
The MVP sends and receives WhatsApp messages through WhatsApp Web automation inside the
Windows Bot on the merchant's PC. The official WhatsApp Cloud API is a backup adapter (phase 6).

## Why
No per-message WhatsApp API charges. Meta charges per message for utility templates and
service replies from 1 October 2026.

## Risks accepted
- WhatsApp's terms restrict unofficial clients. A merchant's number can be banned.
- WhatsApp Web changes can break the bot without warning.
- Shopify App Store review may question an app built on it.

## Mitigations
- Reply mainly to customers who wrote first; a low daily cap on cold messages.
- Human-like read and typing delays, daily send cap (`apps/windows-bot/relaybot/pacing.py`).
- Merchant accepts the risk at onboarding.
- Every adapter implements one interface, so the Cloud API adapter can replace it per merchant.
