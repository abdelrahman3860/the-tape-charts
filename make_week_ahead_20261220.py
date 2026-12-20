
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
plt.rcParams.update({"font.family": "DejaVu Sans"})
fig = plt.figure(figsize=(16, 9), dpi=100)
fig.patch.set_facecolor("#0d1117")
ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 1600); ax.set_ylim(900, 0); ax.axis("off")
ax.text(50, 68, "The week ahead: Dec 21 to 25", color="white", fontsize=42, fontweight="bold", va="center")
ax.text(50, 124, "A short holiday week with one big inflation report. Times are Pacific (PT).", color="#cfd8dc", fontsize=22, va="center")
days = [
 ("MON 21", [("Before open", ["Anthropic joins", "the Nasdaq-100"]), ("1:00 PM", ["House votes on", "limits for AI chip", "sales to China"])]),
 ("TUE 22", [("7:00 AM", ["How people feel", "about the economy"]), ("Last day", ["Sign up for", "Obamacare plans", "starting Jan 1"]), ("After close", ["KB Home earnings", "(homebuilder)"])]),
 ("WED 23", [("5:30 AM", ["Fed's favorite", "inflation measure", "(PCE, November)"]), ("5:30 AM", ["Economic growth", "update (GDP)"]), ("7:00 AM", ["New home sales"])]),
 ("THU 24", [("5:30 AM", ["Weekly jobless", "claims"]), ("10:00 AM", ["Stock market", "closes early"])]),
 ("FRI 25", [("All day", ["Christmas Day"]), ("", ["Markets closed"])]),
]
w = 290; gap = 12; x0 = 50
hl = {"WED 23": "#f9a825", "MON 21": "#ef5350", "TUE 22": "#66bb6a"}
for i, (d, items) in enumerate(days):
    x = x0 + i * (w + gap)
    col = hl.get(d, "#42a5f5")
    ax.add_patch(FancyBboxPatch((x, 170), w, 600, boxstyle="round,pad=0,rounding_size=18", fc="#161b22", ec=col, lw=3))
    ax.add_patch(FancyBboxPatch((x, 170), w, 78, boxstyle="round,pad=0,rounding_size=18", fc=col, ec=col))
    ax.text(x + w/2, 209, d, color="#0d1117", fontsize=30, fontweight="bold", ha="center", va="center")
    y = 278
    for t, lines in items:
        if t:
            ax.text(x + 18, y, t, color=col, fontsize=20, fontweight="bold", va="top"); y += 34
        for l in lines:
            ax.text(x + 18, y, l, color="white", fontsize=21, va="top"); y += 33
        y += 26
ax.text(50, 812, "Red = Congress.   Green = health coverage deadline.   Yellow = inflation.", color="#cfd8dc", fontsize=19)
ax.text(50, 862, "Source: BEA, House Republican Cloakroom, Politico, CMS (via CNBC), Conference Board, Census, Labor Dept. (via FRED), NYSE. As of Dec 20, 2026.", color="#9e9e9e", fontsize=15)
ax.text(1550, 812, "The Tape", color="white", alpha=0.6, fontsize=28, fontweight="bold", ha="right")
fig.savefig("/workspace/the-tape-charts/charts/2026-12-20-week-ahead.png", dpi=100, facecolor=fig.get_facecolor())
