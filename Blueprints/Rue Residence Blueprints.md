---
tags: [blueprints, house-plans, architecture]
project: Rue Residence
status: sample / not-for-construction
created: 2026-08-08
---

# 🏠 Rue Residence — Blueprint Set

A complete 9-sheet architectural drawing set for a one-story, 3-bedroom
single-family residence with an attached 2-car garage, drawn in classic
blueprint style on ARCH D (24" × 36") sheets at true drafting scales.

![[Rue Residence Blueprints.pdf]]

## Sheet index

| Sheet | Title | Scale |
|-------|-------|-------|
| G-001 | Cover sheet, index & general notes | as noted |
| C-101 | Site plan | 1" = 10'-0" |
| S-101 | Foundation plan | 1/4" = 1'-0" |
| A-101 | Floor plan | 1/4" = 1'-0" |
| A-201 | Exterior elevations — front & rear | 1/4" = 1'-0" |
| A-202 | Exterior elevations — left & right | 1/4" = 1'-0" |
| A-301 | Building section & typical wall section | 1/2" & 1" = 1'-0" |
| A-601 | Door, window & room finish schedules | N.T.S. |
| E-101 | Electrical plan | 1/4" = 1'-0" |

## The house

- **Footprint:** 60' × 32' (1,920 SF) — 1,436 SF conditioned + 484 SF garage
- **Program:** 3 bedrooms + office, 2.5 baths, great room, island kitchen,
  laundry/mud room, walk-in closet, covered entry porch
- **Structure:** slab-on-grade with continuous footings, 2×6 exterior walls,
  pre-engineered trusses @ 24" o.c., 5:12 gable roof, 9'-0" ceilings

## Code alignment (referenced throughout the set)

- 2021 **IRC** — egress (R310), smoke/CO alarms (R314/R315), garage
  separation (R302.5.1/R302.6), safety glazing (R308.4), anchor bolts
  (R403.1.6), wall bracing (R602.10), attic ventilation (R806)
- 2021 **IECC**, Climate Zone 4A — R-60 ceiling, R-20 + R-5ci walls,
  R-10 slab edge, U-0.30 fenestration, 3 ACH50
- **NEC** — GFCI (210.8), AFCI (210.12), receptacle spacing (210.52)

> [!warning] Not for construction
> This is a sample/study set prepared without a specific site. It must be
> adapted, verified against local amendments, and sealed by a licensed
> design professional before any permit application or construction.

## Regenerating

The set is fully parametric Python (matplotlib). To rebuild the PDF:

```bash
pip install matplotlib
python3 generator/blueprints.py "Rue Residence Blueprints.pdf"
```
