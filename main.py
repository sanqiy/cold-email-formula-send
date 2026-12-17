"""Reusable cold-email formula, capped at 1000 characters.

Design choices: three subject angles (personal, trigger, peer proof)
so a rep can A/B test; the opener forces one real observation about
the prospect instead of a fake compliment; the CTA offers a useful
one-pager even on a 'no', which lowers reply friction; the follow-up
gives an easy 'later' exit, which paradoxically earns more replies.
Every blank is a {{placeholder}} so any product can slot in.
"""
from pathlib import Path

FORMULA = """SUBJECTS (pick one):
1. {{first_name}}, quick idea for {{company}}'s {{pain}}
2. {{company}} + {{trigger}}: worth 12 minutes?
3. {{peer}} cut {{metric}} by {{result}}; {{company}} next?

OPENER:
Hi {{first_name}} — noticed {{specific_trigger: hire/launch/post}} at {{company}}. Teams like yours usually tell us {{pain}} eats {{hours}} hrs/week.

BODY:
{{product}} fixes that by {{one_mechanism}}, so you get {{outcome}} without {{usual_cost_or_risk}}. Proof: {{customer}} saw {{result}} in {{timeframe}}.

CTA:
Open to a 12-min look Tue or Thu? I'll bring a one-page plan for {{company}} — reply 'send' and it's yours either way.
— {{sender}}, {{title}}

FOLLOW-UP (day 3):
{{first_name}}, floating this up: if {{pain}} isn't a priority, reply 'later' and I'll close the loop. If it is, 12 minutes Thu?"""

def main() -> None:
    assert len(FORMULA) <= 1000, len(FORMULA)
    dest = Path("/output/entry.txt")
    try:
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(FORMULA + "\n", encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(FORMULA + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
