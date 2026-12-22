import pandas as pd, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

df = pd.read_csv("/workspace/the-tape-charts/cb_confidence_history.csv")
df = df.set_index("Indicator").T
df.index = pd.to_datetime(df.index, format="%m-%Y")
df = df.sort_index().astype(float)
head = df["Consumer Confidence Index (1985=100)2"].copy()
exp = df["Expectations Index"].copy()
# November 2026 revised in the Dec 22 release: headline 102.4; expectations = 73.8 + 9.2 = 83.0
head[pd.Timestamp("2026-11-01")] = 102.4
exp[pd.Timestamp("2026-11-01")] = 83.0
dec = pd.Timestamp("2026-12-01")
head[dec] = 92.2
exp[dec] = 73.8
head = head.sort_index(); exp = exp.sort_index()
pd.DataFrame({"headline": head, "expectations": exp}).to_csv("/workspace/tape-explainer-1222/cb_confidence_chart_data.csv")

BG="#0b0f14"; FG="#f2f5f8"; GRID="#2a3440"; ACC="#ffb000"; RED="#ff4d4f"; BLUE="#4aa3ff"
plt.rcParams.update({"font.family":"DejaVu Sans","text.color":FG,"axes.labelcolor":FG,"xtick.color":FG,"ytick.color":FG,"axes.edgecolor":GRID})
fig,(a1,a2)=plt.subplots(2,1,figsize=(16,9),dpi=100,facecolor=BG,sharex=True,gridspec_kw={"height_ratios":[1.15,1]})
fig.subplots_adjust(left=0.07,right=0.95,top=0.82,bottom=0.1,hspace=0.14)
for a in (a1,a2):
    a.set_facecolor(BG); a.grid(axis="y",color=GRID,lw=0.8); a.set_axisbelow(True)
    for k in ("top","right"): a.spines[k].set_visible(False)
    a.tick_params(labelsize=14)

a1.plot(head.index, head.values, color=ACC, lw=3, marker="o", ms=5)
a1.set_ylabel("Confidence index (1985=100)", fontsize=14)
nov = pd.Timestamp("2026-11-01")
a1.scatter([nov],[102.4], s=140, color=FG, zorder=6)
a1.scatter([dec],[92.2], s=170, color=RED, zorder=6)
a1.annotate("Nov: 102.4\n(revised)", (nov,102.4), xytext=(-80,30), textcoords="offset points", ha="center", fontsize=15, fontweight="bold", color=FG)
a1.annotate("Dec: 92.2\nDown 10.2 points", (dec,92.2), xytext=(-120,-62), textcoords="offset points", ha="center", fontsize=16, fontweight="bold", color="#ff8d8f",
            arrowprops=dict(arrowstyle="-", color="#ff8d8f", lw=1.4))
a1.annotate("Economists expected\nabout 101.5", (dec,101.5), xytext=(-215,12), textcoords="offset points", ha="center", fontsize=14, color=BLUE, fontweight="bold",
            arrowprops=dict(arrowstyle="->", color=BLUE, lw=1.4))
a1.scatter([dec],[101.5], s=90, facecolors="none", edgecolors=BLUE, lw=2.2, zorder=6)
a1.set_ylim(78, 118)

a2.plot(exp.index, exp.values, color=BLUE, lw=3, marker="o", ms=5)
a2.axhline(80, color=RED, lw=2, ls="--")
a2.text(exp.index[0], 81.2, "80: the level the Conference Board says often signals a recession ahead", color="#ff8d8f", fontsize=13, fontweight="bold")
a2.scatter([dec],[73.8], s=170, color=RED, zorder=6)
a2.annotate("Dec: 73.8\nBack under 80", (dec,73.8), xytext=(-140,-8), textcoords="offset points", ha="center", fontsize=15, fontweight="bold", color="#ff8d8f")
a2.annotate("Nov: 83.0", (nov,83.0), xytext=(-70,16), textcoords="offset points", ha="center", fontsize=14, fontweight="bold", color=FG)
a2.set_ylabel("Outlook for the next 6 months", fontsize=14)
a2.set_ylim(50, 98)
a2.set_xlim(exp.index[0] - pd.Timedelta(days=20), dec + pd.Timedelta(days=75))

fig.text(0.07,0.925,"Consumer confidence gave back almost all of November's jump",fontsize=30,fontweight="bold",color=FG)
fig.text(0.07,0.865,"The Conference Board index fell to 92.2 in December. Economists expected about 101.5.",fontsize=18,color="#b8c2cc")
fig.text(0.07,0.03,"Chart as of Dec 22, 2026.  Source: The Conference Board (Dec 22, 2026 release; earlier months via Macro DataHub). Consensus: Econoday.",fontsize=12,color="#8a96a3")
fig.text(0.95,0.03,"The Tape",fontsize=20,fontweight="bold",color="#5c6873",ha="right")
fig.savefig("/workspace/the-tape-charts/charts/2026-12-22-consumer-confidence-drop.png",facecolor=BG)
print(pd.DataFrame({"headline": head, "expectations": exp}).tail(6))
