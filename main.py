# soul-food-truck: four-line game pitch for "The Hundred-Play Pitch Jam".
# Writes the pitch to /output/entry.txt (and prints it).
import os

LINES = [
    "Name: Soul Food Truck",
    "Hook: You run the only food truck ghosts can taste, parked at the graveyard gate at midnight, cooking the last meals the dead still crave.",
    "Core loop: In the first 30 seconds a ghost floats up and orders its final meal, and you chop, fry, and plate from a shrinking pantry before its patience — and its shape — fades.",
    "Why replay: Every night a different crowd arrives with new cravings, allergies, and grudges, and regulars return with harder orders and bigger tips, building toward the night the graveyard's oldest ghost finally orders.",
]

PITCH = "\n".join(LINES)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(PITCH)
print(PITCH)
