## 1. The Competition Loop (A/B Testing)

Multiple prompt variants run simultaneously. Traffic allocated via Thompson Sampling (multi-armed bandit). Each day, scores are tallied and better-performing variants get a larger share of calls the next day.

**Traffic Allocation**

- Each variant gets a % of total daily calls
- Floor traffic: 10% minimum — no variant ever drops below this
- Daily rebalancing based on hit scores from the previous day

**Retirement Logic**

- If a variant stays at floor traffic for 5+ consecutive days → retire it
- On retirement: take the top 2 performing variants
- Build the new hybrid seed using **section-level inheritance**:
    - Best-performing `intro` from Variant A
    - Best-performing `objection_handling` from Variant B
    - Not a full prompt merge — inherit section by section based on individual section scores
- Introduce hybrid as new seed, restart the cycle

---

## 2. The Self-Improvement Loop

Each prompt variant has a dedicated improvement bot watching only its own calls. Nightly, each bot proposes changes to improve its variant's hit score.

**How changes are made (Agentic Context Engineering)**

- Do NOT rewrite the whole prompt overnight
- Make small, targeted edits to specific sections only (persona, intro, prospecting, probing, pitching)
- Each change must come with a reason logged against the section it touched
- If a section's score is not declining, leave it alone

**What the bot watches**

- Overall hit score trend for its variant
- Per-section compliance scores (see Section 4)
- Patterns from the global memory bank (winning hooks, anti-patterns)

---

## 3. Version Control

- Every change to every variant is versioned with a timestamp
- Score graph tracked over time per variant — if the graph is flat or declining for 3+ days, trigger a rollback review
- Rollback is section-level where possible, not full prompt rollback
- Every change logged with: section touched, reason, score before/after

---

## 4. The Scorer (LLM-as-Judge)

The scorer evaluates calls and produces the hit score that drives both loops.

**Current dimensions**

- `lead_score` (0–100): overall conversion probability
- `sentiment_score` (-100 to +100)
- `call_outcome`: Meeting Booked / Callback Requested / Not Interested / etc.

**To add: Section-level compliance scoring** Score each segment of the call independently, not just the whole call:

- Did Kush open with only the lead's name? (no intro before booking moment)
- Did it ask only one question per turn?
- Did it avoid mentioning pricing/fees/numbers?
- Did it follow detour-mine-bridge when lead went off-script?
- Did it switch to Hindi/Hinglish when the lead did?

**To add: Frustration signal tracking**

- Reprompt rate (lead asked Kush to repeat itself)
- Requests for a human agent
- Abrupt topic changes
- Very short one-word responses mid-call (disengagement signal)

**To add: Acoustic/sentiment signals**

- Call duration vs expected
- Interruption count (from Retell metadata)
- These feed into scorer as secondary signals — not primary hit score drivers yet

---

## 5. Pre-Call Context (Optional / Paid Tier)

- If we have prior call history for a lead, feed it to the active prompt at call time (contextual bandit)
- This lets the variant pick up where the last call left off
- We don't always have this — works only for returning leads
- Could be positioned as a paid add-on feature for clients who want deeper personalization
- Long-term: move toward full contextual bandit (traffic allocation uses pre-call signals, not just past performance)

---

## 6. Regression Gate (Before Prompt Goes Live)

- Before any nightly improvement is applied, run it against a small set of curated reference transcripts (start with 10–15)
- Block the change if compliance score or hit score drops >10% vs baseline
- Prevents the improvement bot from shipping regressions undetected

---

## 7. Long-Term Rewarding

Not building now, but design for it:

- Track which leads actually purchased after the call (CRM signal)
- Feed this back as a long-term reward signal — separate from short-term hit score
- Allows the system to distinguish "booked a call" from "actually converted"

---

## The Two Loops — Summary

```
Competition Loop (daily)
  └── Multiple variants compete for traffic
  └── Thompson Sampling rebalances each day
  └── Floor: 10% | Retirement: 5 days at floor
  └── Hybrid seed on retirement (section-level inheritance)

Self-Improvement Loop (nightly)
  └── Each variant's bot watches its own calls
  └── Makes small section-level edits (ACE)
  └── Logs reason for every change
  └── Regression gate before deployment
  └── Version control + score graph for rollback
```

---

## What's Not Being Built Yet

- Synthetic adversarial caller bot (simulate average lead for testing) — later
- Full acoustic sentiment analysis — later
- Long-term purchase reward signal — later
- Full contextual bandit (pre-call signals) — later

--- 
Prompt:
- our hit score isn't binary, we have a score given as a percentage of how well the call went. You could look through the context i have given you in the project. 
- I want to add agentic context engineering, i do not want to change the whole prompt overnight, i want to change it little by little in areas it seems to be failing. 
- We could also pitch having previous context on who we are calling, but we don't always have context of that person we are calling. maybe could get people to pay extra if they want that?
- We should use section level inheritance when we retire and get in a new prompt yes. that's is smart
- We should also analyze the calls in a sentimental way, i need to work on the evaluation bot for that will do.

For the Hamming ai stuff

- Scoring should also be done individually for all the different sections instead of judging the call as a whole, makes sense.
- We could also train a bot to act like the average person we would call. This could be done on the long term, not now though.
- Test the new hybrid on a few transcripts before letting hit the real calls. 

All these seem good enough now, make me a document like i gave you right now for the proposal.
