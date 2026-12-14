"""Write one exact Bitcoin price call for Friday, Dec 18, 2026.

Spot was about $46,700 on Dec 14, 2026, down about 2.6% on the day,
with three central banks weighing rate hikes. The call prices in
continued ETF outflows and leveraged-long unwinds into thin
December liquidity.
"""

import os

CALL = (
    "Bitcoin closes Friday, Dec 18 at $45,850: three central banks "
    "weighing rate hikes keep ETF outflows and leveraged longs "
    "unwinding into thin December liquidity."
)


def validate(call: str) -> str:
    """Return the call if it fits the gate: one line, 1-160 chars."""
    text = call.strip()
    if not text or "\n" in text or len(text) > 160:
        raise ValueError(f"call must be one line of 1-160 chars, got {len(text)}")
    if "$" not in text:
        raise ValueError("call must name an exact dollar figure")
    return text


def main() -> None:
    text = validate(CALL)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text + "\n")


if __name__ == "__main__":
    main()
