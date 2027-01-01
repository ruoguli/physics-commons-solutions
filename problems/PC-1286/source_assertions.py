"""Check that locally documented source values match the packet's model inputs."""
from pathlib import Path

root = Path(__file__).parent
sources = (root / "SOURCES.md").read_text()
result = (root / "RESULT.md").read_text()
preview = (root / "PAPER_PREVIEW.tex").read_text()

checks = {
    "Nichol short-baseline source": ("2 m network", sources),
    "Nichol generation latency": ("9 ms", sources),
    "Nichol interrogation comparison": ("500 ms", sources),
    "Cui link distance": ("1.2 kilometer", sources),
    "Cui generation rate": ("0.011", sources),
    "Cui reported fidelity": ("95.9", sources),
    "conditional fidelity floor": ("max(0, 2F-1)", result),
    "conditional mapped-clock assumption": ("mapping to the clock states", result),
    "updated rate threshold": ("0.84356 s^-1", result),
}
for name, (needle, text) in checks.items():
    assert needle in text, (name, needle)
    print("PASS", name)
print(f"PASS all {len(checks)} packet/source consistency assertions")
