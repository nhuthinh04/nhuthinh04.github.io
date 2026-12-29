---
layout: page
title: Magnetically Actuated Kresling Origami Dynamics
description: Spatial dynamic modeling of magnetically actuated Kresling origami with a bar-and-hinge framework and RK4 time integration.
video: assets/video/kresling_mag_arm_s_shape.mp4
importance: 5
category: Origami Metamaterials
related_publications: true
---

**Status:** In preparation for ICOMMA 2027 · {% cite nguyen2026spatial %}  
**Affiliation:** Origami Technology Lab, HUST

<style>
  .vgrid { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 0.8rem; margin: 0.8rem 0 1.4rem; }
  .vgrid figure { margin: 0; }
  .vgrid video { display: block; width: 100%; height: auto; border-radius: 4px; }
  .vgrid figcaption { margin-top: 0.35rem; font-size: 0.8rem; line-height: 1.4; color: var(--global-text-color-light); }
  @media (max-width: 720px) { .vgrid { grid-template-columns: 1fr; } }
</style>

All animations come from simulations with a 3D bar-and-hinge model, six magnetic particles on a rigid plate, RK4 time integration, and an assumed damping ratio of 10%. Open a video full screen to read the plots.

**Single cell**

<div class="vgrid">
  <figure><video src="{{ '/assets/video/kresling_mag_fold_open.mp4' | relative_url }}" controls autoplay loop muted playsinline preload="metadata"></video><figcaption>Two 85 mT field pulses fold and reopen the cell. It keeps its state when the field is off.</figcaption></figure>
  <figure><video src="{{ '/assets/video/kresling_mag_pulse_threshold.mp4' | relative_url }}" controls autoplay loop muted playsinline preload="metadata"></video><figcaption>A 52 mT pulse folds the cell, a 44 mT pulse does not (0.1 s pulses).</figcaption></figure>
  <figure><video src="{{ '/assets/video/kresling_mag_plate_tilt.mp4' | relative_url }}" controls autoplay loop muted playsinline preload="metadata"></video><figcaption>Under a 50 mT rotating field the top plate tilts and follows the field. The 1.4° tilt is drawn 8 times larger.</figcaption></figure>
</div>

**Two layers**

<div class="vgrid">
  <figure><video src="{{ '/assets/video/kresling_mag_two_layers.mp4' | relative_url }}" controls autoplay loop muted playsinline preload="metadata"></video><figcaption>One uniform field addresses each layer: nine pulses of 35 to 95 mT visit all four open and folded states.</figcaption></figure>
  <figure><video src="{{ '/assets/video/kresling_mag_pulse_order.mp4' | relative_url }}" controls autoplay loop muted playsinline preload="metadata"></video><figcaption>The order of two 60 mT pulses sets the final state.</figcaption></figure>
</div>

**Comparison with the experiments of Wu et al. (PNAS, 2021)**

<div class="vgrid">
  <figure><video src="{{ '/assets/video/kresling_mag_bending_two_unit.mp4' | relative_url }}" controls autoplay loop muted playsinline preload="metadata"></video><figcaption>Two-unit samples: the predicted tilt of the top plate is within 5° of the measurement.</figcaption></figure>
  <figure><video src="{{ '/assets/video/kresling_mag_chain_stretch.mp4' | relative_url }}" controls autoplay loop muted playsinline preload="metadata"></video><figcaption>A rotating field stretches a 12-cell chain step by step: +8.6 cm after 7 s, measured +8.1 cm.</figcaption></figure>
  <figure><video src="{{ '/assets/video/kresling_mag_chain_contract.mp4' | relative_url }}" controls autoplay loop muted playsinline preload="metadata"></video><figcaption>Reversing the rotation contracts the chain too far: 3.9 cm shorter than the folded chain at rest, measured 0.</figcaption></figure>
</div>

**Bending arms**

<div class="vgrid">
  <figure><video src="{{ '/assets/video/kresling_mag_arm_bend.mp4' | relative_url }}" controls autoplay loop muted playsinline preload="metadata"></video><figcaption>Open cells move the bending point along the arm. The model bends too easily in weak fields (10 mT: 66°, measured 21°).</figcaption></figure>
  <figure><video src="{{ '/assets/video/kresling_mag_arm_u_turn.mp4' | relative_url }}" controls autoplay loop muted playsinline preload="metadata"></video><figcaption>A turning field bends the arm into a U. This does not reproduce the experiment, where the arm rises into an arch.</figcaption></figure>
  <figure><video src="{{ '/assets/video/kresling_mag_arm_s_shape.mp4' | relative_url }}" controls autoplay loop muted playsinline preload="metadata"></video><figcaption>Alternating moments give an S-shaped 18-cell arm that bends in every direction.</figcaption></figure>
  <figure><video src="{{ '/assets/video/kresling_mag_arm_curl.mp4' | relative_url }}" controls autoplay loop muted playsinline preload="metadata"></video><figcaption>The same arm curls into a ring. The lifting stage of the experiment is not simulated.</figcaption></figure>
</div>

### Problem
Embedding magnetic moments in origami facets allows wireless, untethered actuation by an external field. Modeling the resulting three-dimensional multi-body dynamics needs a structural model that is accurate for folding and fast enough for dynamic simulation.

### Approach
- **Spatial bar-and-hinge network.** Panel stretching, facet bending, and crease folding are represented by bars and hinges.
- **Magnetic actuation.** Torques and forces from distributed magnetic moments in an external field are coupled to the structural model.
- **Time integration.** The equations of motion are solved with a fourth-order Runge–Kutta (RK4) scheme.
- **Single-unit comparison.** The open-source Newton-Physics engine is used only to compare results for a single unit.
- **Addressable arrays.** Because the field direction relative to each magnetic moment sets the torque, a sequence of field pulses can fold or open individual cells in arrays and stacks.
