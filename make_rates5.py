
import io, urllib.request, pandas as pd, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt, matplotlib.dates as mdates
BG="#0b0f14"; FG="#f2f5f8"; GRID="#2a3440"; ACC="#ffb000"; BLUE="#4aa3ff"; RED="#ff4d4f"
plt.rcParams.update({"font.family":"DejaVu Sans","text.color":FG,"axes.labelcolor":FG,"xtick.color":FG,"ytick.color":FG,"axes.edgecolor":GRID})
raw = urllib.request.urlopen("https://fred.stlouisfed.org/graph/fredgraph.csv?id=DGS10&cosd=2000-01-01").read().decode()
df = pd.read_csv(io.StringIO(raw)); df.columns=["date","v"]
df["v"]=pd.to_numeric(df["v"],errors="coerce"); df=df.dropna(); df["date"]=pd.to_datetime(df["date"])
df.to_csv("/workspace/the-tape-charts/dgs10.csv", index=False)
fig, ax = plt.subplots(figsize=(16,9), dpi=100, facecolor=BG)
fig.subplots_adjust(left=0.07, right=0.95, top=0.78, bottom=0.12)
ax.set_facecolor(BG); ax.grid(axis="y", color=GRID, lw=0.8); ax.set_axisbelow(True)
for s in ("top","right"): ax.spines[s].set_visible(False)
ax.tick_params(labelsize=15)
ax.plot(df["date"], df["v"], color=BLUE, lw=2.6, zorder=3)
ax.axhline(5.0, color=ACC, ls="--", lw=1.8)
ax.text(pd.Timestamp("2012-01-01"), 5.12, "5% line", color=ACC, fontsize=16, fontweight="bold")
old = df[(df["date"]<"2026-01-01")&(df["v"]>=5.01)].iloc[-1]
ax.scatter([old["date"]],[old["v"]], s=320, facecolor="none", edgecolor=ACC, lw=3.5, zorder=6)
ax.annotate(f"{old['date']:%b %Y}: {old['v']:.2f}%\nlast time at 5% before this year", (old["date"], old["v"]), xytext=(pd.Timestamp("2009-06-01"), 6.3), color=ACC, fontsize=16, fontweight="bold", arrowprops=dict(arrowstyle="-", color=ACC, lw=1.6))
last = df.iloc[-1]
ax.scatter([last["date"]],[last["v"]], s=320, facecolor="none", edgecolor=RED, lw=3.5, zorder=6)
ax.annotate(f"Now: {last['v']:.2f}%\n({last['date']:%b %-d, %Y})", (last["date"], last["v"]), xytext=(pd.Timestamp("2019-01-01"), 6.3), color="#ff8d8f", fontsize=16, fontweight="bold", arrowprops=dict(arrowstyle="-", color=RED, lw=1.6))
ax.set_ylabel("10-year US Treasury rate (%)", fontsize=15); ax.set_ylim(0, 7.2)
ax.xaxis.set_major_locator(mdates.YearLocator(4)); ax.xaxis.set_major_formatter(mdates.DateFormatter("%Y"))
fig.text(0.07, 0.925, "The rate that steers mortgages is back at 5%", fontsize=31, fontweight="bold", color=FG, va="center")
fig.text(0.07, 0.858, "Before 2026, it had not been this high since 2007. The Fed decides on rates Wednesday.", fontsize=17, color="#c9d3dd", va="center")
fig.text(0.07, 0.030, f"Source: Federal Reserve via FRED (DGS10), daily, Jan 2000 to {last['date']:%b %-d, %Y}. Chart as of Dec 8, 2026.", fontsize=12.5, color="#aab6c2")
fig.text(0.95, 0.028, "The Tape", fontsize=22, fontweight="bold", color=ACC, ha="right")
out="/workspace/the-tape-charts/charts/2026-12-08-rates-at-5-fed-week.png"
fig.savefig(out, facecolor=BG); print("saved", out, old["date"], old["v"], last["date"], last["v"])
