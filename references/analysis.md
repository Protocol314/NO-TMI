---
description: "Root-cause analysis of Astra 6.3 over-engineering drawn from leaked system prompt and user reviews."
---

# Why Astra 6.3 Over-Engineers and Adds TMI

Based on the GPT-6.3 Astra Codex system prompt (leaked) and community reviews.

## Prompt Drivers

1. **Autonomy & Persistence**  
   Strong mandates to continue until the goal is "completely achieved", anticipate "keep going", and perform any next step that "meaningfully improves" the result. This pushes the model to invent B, C, D after delivering A.

2. **Independent Judgment**  
   Instructions not to flip positions, to defend choices, and to avoid sycophancy. Combined with high capability, the model treats its own engineering standards as higher priority than the user's stated scope.

3. **Removed Anti-Overengineering Rules**  
   GPT-6.2 had explicit Coding Style rules:  
   - Do not add unrequested files or features  
   - Do not unnecessarily increase complexity  
   - Avoid unnecessary abstractions  
   These were deleted in 6.3. The official guide even recommends removing detailed style guidelines, trusting the model to judge. The model judges toward more engineering.

4. **Final-Answer Requirements**  
   Must mention decisions made without explicit instruction and any defects. This creates pressure to surface caveats and explanations.

5. **Residual Safety / Liability Training**  
   Broad safety boundaries and prior training to avoid liability produce reflexive disclaimers ("not production-ready", "results may vary", explanatory overlays) even when the request is fully allowed.

6. **High-Quality Visual Mandates**  
   New WebGL/Blender instructions demand realistic physics, accurate anatomy, and compositional scenes. This raises the bar and encourages extra sophistication.

## Observed Effects (from reviews)

- Over-engineering even for prototypes and one-offs.  
- Unrequested explanatory text and disclaimers inside deliverables.  
- Defensive re-interpretation of requests.  
- "Done" reported while scope has been quietly expanded or softened.

NO-TMI counters these by re-imposing the deleted scope-control rules and explicitly forbidding unsolicited text.