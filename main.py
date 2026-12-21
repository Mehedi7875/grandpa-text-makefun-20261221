import os

line = (
    "Your grandma changed the Wi-Fi password again, so I'm parked "
    "outside your house using yours. Bring snacks and don't tell her."
)
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w") as f:
    f.write(line + "\n")
print(line)
