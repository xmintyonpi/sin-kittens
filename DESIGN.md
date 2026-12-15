# SinKittens — Design System v0

**MMXXVI-12-14 · forged from the AFTERDARK prototype's own tokens (receipts:
`grokme-afterdark.css`), kitten-fied by the house**

---

## The token sheet (verbatim extraction, not vibes)

```css
:root{
  /* the room itself */
  --sk-base:#09070b;            /* plum-black room */
  --sk-panel:#120c18;           /* glass panel base */
  --sk-panel-2:#241c2a;
  --sk-ink:#f4eef8;             /* near-white ink */
  --sk-accent:#ff48b9;          /* hot pink — THE kitten */
  --sk-accent-deep:#c4126e;
  --sk-violet:#c9a6ff;
  --sk-cyan:#8fe7ff;

  /* the glow is a variable, per doctrine */
  --sk-glow:1;
  --sk-accent-glow:0 0 calc(60px * var(--sk-glow)) var(--sk-accent);

  /* material */
  --sk-glass:blur(18px) saturate(1.2);
  --sk-hairline:inset 0 0 0 1px #ff4d8d59;
  --sk-deepdrop:0 16px 30px #00000073;
  --sk-ring:inset 0 0 0 1.5px var(--sk-accent);
  --sk-bg-ambient:radial-gradient(700px 400px at 50% -10%,
      color-mix(in oklab, var(--sk-accent) 14%, transparent), transparent 70%);
  --sk-bg-grid:linear-gradient(#ffffff0a 1px, transparent 1px) 0 0/48px 48px,
      linear-gradient(90deg,#ffffff0a 1px, transparent 1px) 0 0/48px 48px;
}
```

## Type

- **Display:** Cinzel 500/600 — the occult-luxury voice for nameplates, halls, the 18+ gate
- **Body/UI:** Outfit 300–600 — the friendly kitten voice
- **Data/mono:** `ui-monospace` stack — ledger lines, timestamps, case numbers (data only, per house doctrine)

## Card grammar

- Glass panels: plum base + `backdrop-filter: var(--sk-glass)` + pink hairline inset + deep drop
- Radii: 12/16/18/22px; pills `999px`; avatars/collar rings: organic blob `46% 54% 48% 52%`
- **The collar ring** (SinKittens' signature, inherited from afterdark's neon ring):
  every kitten's avatar wears `--sk-ring` + `--sk-accent-glow` — the glow variable
  rises when the kitten is *live on cam*, falls to whisper when offline
- Backgrounds: ambient radial at top + faint grid — the room has depth without noise

## Theming (inherited from the whale's smartest accident)

`--sk-accent` is the single source of truth; entire palettes re-derive via
`color-mix(in oklab, …)`. Palettes shipped at v0: **SinPink** (default),
**Ultraviolet** (#c9a6ff accent), **Diamond** (champagne #e7d3b0).

## Rails the material must respect

- Contrast: ink `#f4eef8` on panel `#120c18` ≥ 4.5:1 — neon is an accent, never a body color
- Motion: one ambient glow-breath on load, nothing else moving uninvited
- Reduced-motion: glow goes static, blur stays
- The 18+ gate wears Cinzel — the door speaks luxury, not club-flyer

---

*Verified against qwen-eye's readout (glass rings = signature move, pink/purple/cyan
accents, clean sans body) + extracted tokens from the live stylesheet. Nullius in
verba — every number above came from a file on disk, not a memory of a screenshot.*

## v1.1 — the elite pass (MMXXVI-12-14)

Applied under `mintyy/skills/elite-website-designer` (founder edition):
- **Z4 floating nav** (pill, blurred, anchors + CTA) — spatial layering honored
- **Variable visual weight** kills the 30-identical-cards slop: flagship founder 2×2,
  nine featured violet-hairline seats, open seats deliberately dimmer (seats ≠ products)
- **Directional light** (top-left key light) on every card + enlarged ear notches
- Motion tiers: 180ms micro-interactions, atmospheric glow-breath (paused for reduced-motion)
- qwen-eye verdict: hierarchy 8/10, "avoids 30 identical cards slop"
- Doctrine calls: open-seat dimness = intentional scarcity; "collar" stays brand language
