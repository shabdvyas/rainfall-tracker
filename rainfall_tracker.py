"""Rainfall Tracker - log daily rainfall and see monthly patterns.

Keeps a simple in-memory log for the session, with totals, averages,
wettest day and a text bar chart. Sample data included for the demo.
No API, no internet needed.
"""

from datetime import date

SAMPLE = [
    ("2026-06-01", 4.2), ("2026-06-02", 0.0), ("2026-06-03", 12.8),
    ("2026-06-04", 0.5), ("2026-06-05", 0.0), ("2026-06-06", 23.4),
    ("2026-06-07", 8.1), ("2026-06-08", 0.0), ("2026-06-09", 2.3),
    ("2026-06-10", 15.6),
]


class RainfallLog:
    def __init__(self):
        self.entries = []  # list of (date, mm)

    def add(self, d, mm):
        self.entries.append((d, mm))
        self.entries.sort()

    def total(self):
        return sum(mm for _, mm in self.entries)

    def rainy_days(self):
        return sum(1 for _, mm in self.entries if mm > 0)

    def wettest(self):
        return max(self.entries, key=lambda e: e[1]) if self.entries else None

    def monthly(self):
        totals = {}
        for d, mm in self.entries:
            totals.setdefault((d.year, d.month), 0.0)
            totals[(d.year, d.month)] += mm
        return totals

    def chart(self):
        if not self.entries:
            return "No data yet."
        peak = max(mm for _, mm in self.entries) or 1
        lines = []
        for d, mm in self.entries:
            bar = "#" * max(0, round(mm / peak * 30))
            lines.append(f"{d} | {bar:<30} {mm:5.1f} mm")
        return "\n".join(lines)

    def summary(self):
        n = len(self.entries)
        if n == 0:
            print("No rainfall data yet.")
            return
        wettest = self.wettest()
        print(f"Days logged:   {n}")
        print(f"Total rain:    {self.total():.1f} mm")
        print(f"Average/day:   {self.total() / n:.1f} mm")
        print(f"Rainy days:    {self.rainy_days()} "
              f"({self.rainy_days() / n * 100:.0f}%)")
        print(f"Wettest day:   {wettest[0]} with {wettest[1]:.1f} mm")
        print("Monthly totals:")
        for (y, m), total in sorted(self.monthly().items()):
            print(f"  {y}-{m:02d}: {total:.1f} mm")
        print("\nDaily chart:")
        print(self.chart())


def demo():
    print("Rainfall Tracker (demo)")
    print("-" * 40)
    log = RainfallLog()
    for raw, mm in SAMPLE:
        log.add(date.fromisoformat(raw), mm)
    log.summary()


def main():
    log = RainfallLog()
    print("=== Rainfall Tracker ===")
    print("Commands: add YYYY-MM-DD mm | summary | chart | quit")
    while True:
        cmd = input("> ").strip()
        if cmd in ("quit", "q", "exit"):
            break
        if cmd == "summary":
            log.summary()
        elif cmd == "chart":
            print(log.chart())
        elif cmd.startswith("add "):
            parts = cmd.split()
            try:
                d = date.fromisoformat(parts[1])
                mm = float(parts[2])
                if mm < 0:
                    raise ValueError
                log.add(d, mm)
                print(f"Logged {mm:.1f} mm on {d}.")
            except (IndexError, ValueError):
                print("Usage: add YYYY-MM-DD mm  (mm must be >= 0)")
        else:
            print("Unknown command. Try: add, summary, chart, quit")
    print("Goodbye - stay dry!")


if __name__ == "__main__":
    import sys
    if "--demo" in sys.argv:
        demo()
    else:
        main()
