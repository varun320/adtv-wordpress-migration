# ADTV Website Change Plan

**Source:** Client meetings on 2026-04-28 (Dan Reynolds, Debbie Tetz, Lori Axler from ADTV; with Joshua, Jason, Mohamed) + internal team review (Josh McCoy, Joshua, Miles, Mohamed).
**Prepared:** 2026-04-29
**Site target:** Replacement build for `https://1.josh.wpfarmpowered.com/adtv` — WordPress / Elementor, hosted at `americandreammedia.ai`.

---

## 1. Strategic Direction (applies site-wide)

### Two Conversion Paths

The entire site collapses to two journeys. Every CTA must resolve to one of these:

| Path | Primary CTA Wording | Goal |
|------|---------------------|------|
| **Path A — Primary** | **Join MediaAI** | Convert visitor into $99/month MediaAI member |
| **Path B — Secondary** | **Learn More About American Dream Media** | Soft-pitch the host opportunity → discovery Zoom |

> Path A is the explicit money path. Path B is consultative — never a direct "become a host" sell.

### Banned Wording (remove site-wide)

These words/phrases must not appear anywhere in copy, buttons, headings, FAQs, or alt text:

- "Apply Now"
- "Become a Host"
- "Casting"
- "Event" used as a recruitment vehicle (the term may stay where it means a real ADTV viewing/promo event, but not as "casting event")

### Tone & Brand Feel

- Hollywood / Emmy / Telly Award-winning prestige
- Black-tie event, exclusive, by-invitation
- Selective, not accessible to everyone
- Consultative selling, not direct selling
- **Cut anything cutesy.** No empower/entertain/inspire taglines.

### Naming Conventions

- "American Dream Media" (or "American Dream Media and Tech") — not "American Dream TV" alone, because the umbrella now includes RSN and other shows.
- "Media AI" — the $99 program. Do **not** call it "Academy" anywhere. (American Dream Academy is a separate internal training tool inside Lightspeed.)
- Use plural "shows," not "the show" — multiple shows exist.

### Pricing Display

- Show **only the $99/month** price point on MediaAI.
- Remove Starter / Growth / Pro tier display entirely from the public site.

---

## 2. Global Navigation

### Current (incorrect)

```
Home   Watch   Academy   Events   Become a Host        [Apply Now]
```

### Required

```
Home   Media AI   Learn More About American Dream Media        [Join MediaAI]
```

Notes:
- **Remove "Watch"** from main navigation. (Watch links remain reachable inside the "Learn More About American Dream Media" page via YouTube / platform logos.)
- **Remove "Become a Host"** as a literal nav label. Replace with "Learn More About American Dream Media."
- The top-right CTA button stays — change from `Apply Now` to **`Join MediaAI`**.
- Order of priority left-to-right matches the conversion priority (MediaAI is primary, ADM is secondary).

---

## 3. Home Page (id 15)

### Hero Section

| Element | Current | Change To |
|---------|---------|-----------|
| Background | Busy looping video | Replace with a calm static or low-motion background. Keep the video asset for short-form/social use, not the hero. |
| Primary CTA button | "Explore the Show" / "Apply Now" | **`Join MediaAI`** — solid blue button, high contrast |
| Secondary CTA button (ghost) | "Watch Now" / "Follow on Social" | **`Learn More About American Dream Media`** — outlined ghost button |
| "New" badge / flashing tag | Present | Remove — too many competing attention points |
| Headline | "Where media meets meaning" | Rewrite to a clear value statement, e.g. "Where local real estate agents thrive on national TV" (final wording owned by Lori — do not lock copy until she confirms) |

The hero must answer "what is this and why should I care?" without depending on the CTAs to explain it.

### Empower / Entertain / Inspire Strip

**Remove entirely.** Off-brand, cutesy. No replacement needed.

### Platform Logos Section ("Your segments air on these networks")

Keep the linked logo grid concept (clickable to each network — major UX win over current site).

**Verify with client which platforms actually carry ADTV before launch:**
- YouTube — confirmed
- Roku — confirmed
- Fire TV — confirmed
- Samsung TV — confirmed
- **Tubi — verify (was on old site, missing on new build)**
- **Bloomberg — verify (was on old site, missing on new build)**
- **Amazon Prime — confirmed NOT carried; keep removed**

### "Become the Authority in Your Market" Promo Block

Currently: blue primary button = "Explore the Host Program" / ghost = "Watch the Show".

**Swap the visual hierarchy:**
- Solid blue primary → **`Watch the Show`**
- Ghost secondary → **`Explore the Host Program`** (linking to "Learn More About American Dream Media")

Reason: Watch is the magnet that softens the host pitch.

### FAQ Section (on home)

- Replace every instance of "host" / "the show" with the consultative wording from Lori's revision doc.
- Use "shows" plural.
- Remove any FAQ that references applying or casting.

---

## 4. Media AI Page (replaces "Academy", id 22)

This is the **primary conversion page**.

### Page Title / Slug

- Rename page from "Academy" to **"Media AI"**.
- Update URL slug accordingly.
- Update logo / wordmark on this page to "Media AI" branding.

### Hero

**Layout pattern** (reference: 2026-04-29 draft screenshot):

- Light / off-white background — clean, professional, not the dark video-noise hero from Home.
- **Two-column composition:**
  - **Left column:** large bold left-aligned headline (display weight, ~5–6× body size) + supporting subheading + two stacked CTAs.
  - **Right column:** elevated "Member" card showing what's inside Media AI — feature checklist with an `ACTIVE` status pill at the bottom.
- Logo top-left, nav top-right, top-right CTA = **`Join MediaAI`** (NOT "Apply Now").

**Headline:**

- Pattern: a soft consultative question that positions Media AI as the accessible entry tier (versus the selective host route).
- Example wording (Lori-owned): *"Not ready for the full network? Start here."* — keep the "you choose your pace" framing.
- **Do not** use the phrase "Apply Now," "Become a Host," or "Casting." References to a "host program" as a *descriptor* (e.g. "the host route") are acceptable so long as the page is not pushing the visitor toward it.

**Subheading:**

- Pattern: "Get the same marketing training, coaching, and community that 1,200+ ADTV hosts use — at a fraction of the cost. Build your brand now. Step on camera when you're ready."
- Final wording from Lori. Keep it grounded in value (training / coaching / community) and outcome (brand → camera-ready).

**CTAs (two-button, left-aligned under subheading):**

- Primary (solid blue): **`Explore Membership`** *or* **`Join MediaAI — $99/month`**.
- Secondary (ghost / outlined): **`Book a Free Call`**.
- No third CTA in the hero.

**Right-side Member card:**

- Header pill: `MEMBER`
- Title: **`Media AI`** (NOT "AD Academy" — see naming rules in §1).
- Feature checklist (4 items, green checkmarks):
  - Marketing Training
  - Community Access
  - Weekly Coaching
  - Content Templates
- Footer pill: `ACTIVE` (blue, lower-right).
- Card has soft shadow, rounded corners, white surface — sits above the page like a floating product card.

**Tagline strip (below hero, optional):**

- "Media + Marketing + Masterminding" → **"Media + Marketing + AI + Real Estate"** (real estate vertical must be visible — current focus even though the brand is vertical-agnostic long-term).

### Pricing

- Show **one tier only: $99/month**.
- Remove Starter / Growth / Pro display entirely.
- Membership signup form leads to the credit-card payment form (PayTrace integration is out of current scope but webhook hand-off must be allowed for).

### Craig Quote Placement

Insert this quote where it fits naturally (e.g. founder card / about section on this page):

> *"You can't gain market share without being a great marketer."* — Craig

Do not force it; under his profile bio is a good fit.

### CTAs Throughout Page

- Every secondary CTA on this page → **`Join MediaAI`**.
- No "Book a Discovery Call" on this page (that belongs on the ADM page).

---

## 5. Learn More About American Dream Media Page (replaces "Become a Host", id 21)

This is the **secondary, consultative conversion page**. Goal: sell the *idea* of being a host so the visitor asks how, not the page asking them to apply.

### Page Title / Slug

- Rename from "Become a Host" to **"Learn More About American Dream Media"** (or a softer variant Lori approves).
- Update URL slug.

### Hero

| Element | Current | Change To |
|---------|---------|-----------|
| Headline | "Become a Number One Agent in Your Market Through National TV" | Soften — e.g. "See how our national network of top-performing real estate agents grew their markets" (final wording from Lori's doc) |
| Primary CTA | "Apply Now" / "Become a Host" | **Remove.** Replace with a single clear "Book a Discovery Call" routed to a Zoom presentation slot |
| Secondary CTA | Various | Remove. Keep page focused on one action. |

### Discovery Call Mechanic

- "Book a Discovery Call" routes into a Zoom presentation (currently Kalena books these manually as City Zooms; future state = Craig's avatar presents on demand).
- Use **GHL native calendar** (NOT Calendly) — GHL's booking widget should be embedded.
- The visitor never sees the words "apply" or "casting." They book a call to learn.

### Body Copy

- Rewrite per Lori's Word doc revisions.
- Reframe every "become a host" instance to "learn how our hosts joined the network" or similar consultative phrasing.
- Keep the social-proof, prestige, and Hollywood framing — that's the magnet.

### FAQ Section (on this page)

- Replace "host" → softer wording per Lori.
- "the show" → "shows" plural.
- Remove FAQs that reference application process / cost / casting.

### Removed Elements

- No "Apply Now" buttons anywhere on the page.
- No pricing for the host program.
- No casting / audition references.

---

## 6. Events Page (id 23)

### Approach

Events page stays, but:

- The page should highlight **real ADTV events** (City Zooms, viewings, live promos) — not casting events.
- Booking integrates with **GHL native calendar** — same widget used for Discovery Call.
- Future state: an "event" can be a scheduled Zoom presentation by Craig's avatar that any qualified visitor can join 24/7.
- Allow visitors to reserve their spot in upcoming sessions.

### Copy

- Avoid the word "casting."
- Position events as "join our next session" / "reserve your seat at our next national showcase."

### Mechanic

- Each event card → CTA → GHL booking widget → confirmation → GHL automation tags the contact for follow-up sequences.

---

## 7. Watch Page (id 24)

### Status

- **Removed from main navigation.**
- Page itself can remain published (or be merged into the "Learn More About American Dream Media" page).
- Watch links stay reachable through:
  - The platform logo grid on Home
  - Embedded "Watch" CTAs inside the "Learn More About American Dream Media" page body
  - YouTube / Roku / Fire TV / Samsung TV / Tubi / Bloomberg deep links

### Reasoning (per Dan)

> "Watch Now pulls them out of why I've got them trapped. They might not make their way back."

Watch is a downstream re-engagement target (post-booking, post-signup), not a primary path.

---

## 8. Footer (id 104)

- Update any nav links to match the new structure (no "Watch", no "Apply Now", no "Become a Host").
- Replace branding references that say "American Dream TV" with "American Dream Media" where appropriate.
- Keep contact / legal / social links.

---

## 9. Header (elementor_library `adtv-header`, id 138)

- Reflect the new global navigation order from §2.
- Top-right CTA button → `Join MediaAI`.
- Logo / wordmark — confirm with client whether master brand is "American Dream Media" or stays as "ADTV" mark.

---

## 10. Backend / Integration Notes (out of website-scope, but flagged)

These are **not** in the current website-build scope but were raised in the meeting and must be tracked:

| Item | Status | Owner |
|------|--------|-------|
| PayTrace payment integration with GHL | Investigate. No native GHL integration. Plan: PayTrace webhook → n8n → GHL contact creation + tag → automation. Bill separately if non-trivial. | Jason |
| Lightspeed (training LMS) integration | Webhook or tag-based hand-off into GHL automations. | Jason |
| 11 Labs voice clone for Craig | In progress. Voice samples recorded last Friday. | ADTV team |
| Avatar (HeyGen v5) | Approved on visual quality. | ADTV team |
| Copywriting engine (Julia-style) | Out of website scope. ADTV must designate writers per pillar (blog / script / social) trained on Claude memory of Craig's voice. | ADTV team |
| WordPress access | Granted to `projects@firstmovers.ai`. Site lives at `americandreammedia.ai`. | Doug (ADTV) — done |

---

## 11. Source-of-Truth & Iteration Process

- Build is on **WordPress / Elementor** (final). Hand-off in code form is **not** the standard delivery; client gets the WordPress install they can edit themselves post-launch.
- Feedback loop: ADTV sends written feedback → first-movers iterates → next iteration delivered same day where possible (target: 4-hour turnaround for copy/CTA changes).
- Pixel-perfect parity required between the HTML mock and the Elementor build before next review.

---

## 12. Iteration Checklist (next deliverable)

- [ ] Global nav updated (§2)
- [ ] Home hero swapped to two clean CTAs (§3)
- [ ] Empower/Entertain/Inspire strip removed (§3)
- [ ] Platform logos verified — Tubi / Bloomberg added if confirmed, Prime stays out (§3)
- [ ] Authority promo block button hierarchy swapped (§3)
- [ ] Academy renamed to Media AI throughout (§4)
- [ ] Tagline updated to include "AI + Real Estate" (§4)
- [ ] Pricing tiers collapsed to single $99 (§4)
- [ ] Craig quote placed on Media AI (§4)
- [ ] "Become a Host" page renamed and softened (§5)
- [ ] All "Apply Now" buttons removed site-wide (§5, global)
- [ ] GHL native calendar embedded for Discovery Call + Events (§5, §6)
- [ ] Watch removed from nav (§2, §7)
- [ ] Footer + Header references aligned (§8, §9)
- [ ] FAQs rewritten per Lori's doc (§3, §5)

---

*End of plan. All copy decisions ultimately owned by Lori Axler; structural decisions confirmed by Dan Reynolds and Debbie Tetz on the 2026-04-28 call.*
