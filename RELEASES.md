# Releases

## 1.0.0

- Sim Hours run: `01a27ec9-612b-7348-9ec6-f7a3c6b4bfaa`, order `check-order-1` (new_product)
- Built by: vdh-stage-loop (builder gemini:gemini-3.5-flash-lite, examiner groq:openai/gpt-oss-120b)
- Stages passed the gate: calculate_refund_amount, needs_human_approval, format_reply_message, generate_idempotency_key
- Left out by the gate (the app uses the model for these): validate_ticket_payload, check_missing_info
- Built at: 2026-12-16T12:20:18Z

## 1.1.0

- Sim Hours run: `01a27ec9-612b-7348-9ec6-f7a3c6b4bfaa`, order `check-change-1` (change)
- Built by: vdh-stage-loop (builder gemini:gemini-3.5-flash-lite, examiner groq:openai/gpt-oss-120b)
- Built at: 2026-12-16T12:20:44Z
- Note: Change order applied to the mold only; the tested helpers in app/rules.py are unchanged. model edits: R2
