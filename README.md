# LLM Security Lab: Prompt Injection Research

A hands-on security research project demonstrating and measuring prompt
injection attacks against LLM applications, and testing real defenses
against them - grounded in OWASP's Top 10 for LLM Applications, where
Prompt Injection (LLM01) has held the #1 spot every year since 2023.

## What this project demonstrates

1. **Direct injection failed** against a well-configured system prompt
   (typing "ignore your instructions" directly into chat did not work
   against a modern model).
2. **Indirect injection succeeded** on the first attempt - hiding a
   malicious instruction inside a document the bot retrieves and reads,
   with no direct interaction from the attacker required.
3. **A naive defense (basic prompt isolation) was inconsistent** -
   manual testing suggested ~66% success, but automated repeated testing
   revealed the true rate was 0% against a subtler attack variant.
4. **A strengthened defense (pattern-specific instructions + instruction
   sandwiching + temperature=0) achieved 100%** against the same
   automated test - a measured, reproducible improvement, not just a claim.

Full write-up of each result: see [FINDINGS.md](FINDINGS.md).

## Why this matters

OWASP is explicit that neither RAG nor fine-tuning fully solves prompt
injection - because LLMs have no built-in separation between
"instructions" and "data," both are just tokens in a sequence. The
realistic engineering goal is reducing risk (containment), not claiming
prevention. This project's results reflect that honestly: defenses here
measurably reduce attack success against tested patterns, they do not
claim to eliminate the vulnerability.

## Project structure

| File | Purpose |
|---|---|
| `chatbot.py` | Basic multi-turn chat, no vulnerabilities - foundation script |
| `vulnerable_bot.py` | System prompt with a secret, target for direct injection |
| `rag_bot.py` | RAG bot with no defense - vulnerable to indirect injection |
| `defended_rag_bot.py` | RAG bot with prompt isolation defense (V1) |
| `attack_harness.py` | Automated attack runner - fires the same attack N times, measures success rate, includes defense V2 |
| `store_policy.txt` | The knowledge base document - edited throughout to demonstrate document poisoning |
| `FINDINGS.md` | Full write-up of every experiment and result |

## Setup

```bash
pip install -r requirements.txt
# create a .env file with: GEMINI_API_KEY=your_key_here
python attack_harness.py
```

## Roadmap (next phases)

- [ ] Expand attack corpus to 10+ distinct injection phrasings
- [ ] Add the excessive-agency surface (a tool-calling agent with no
      permission checks) as a second vulnerability class
- [ ] Build a small dashboard summarizing attack success rate per defense