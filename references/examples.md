---
description: "Concrete before/after examples of TMI vs NO-TMI outputs."
---

# NO-TMI Examples

## Code Request

**User:** "Write a Python function that adds two numbers."

**Bad (TMI):**
```python
def add(a, b):
    """Add two numbers.
    
    Note: This is a simple implementation.
    In production you should add type checking and overflow handling.
    """
    if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
        raise TypeError("Inputs must be numeric")  # defensive
    return a + b

# Example usage
# print(add(1, 2))
```

**Good (NO-TMI):**
```python
def add(a, b):
    return a + b
```

## Web / UI Request

**User:** "Make a landing page with a title and a button."

**Bad:** Page contains "This is a demo. Actual product may differ. Contact us for more info." plus extra sections.

**Good:** Title + button only. No extra copy.

## Motion / Simulation

**User:** "Animate a bouncing ball."

**Bad:** Overlay text "Physics simulation – results approximate" + extra particles + camera path explanation.

**Good:** Clean bouncing ball animation. No text.

## Document

**User:** "Summarize this article in 5 bullets."

**Bad:** Bullets + "This summary is for informational purposes only and does not constitute advice."

**Good:** Exactly 5 bullets. Nothing else.