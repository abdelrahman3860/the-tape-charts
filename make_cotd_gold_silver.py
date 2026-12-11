
import pandas as pd, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt, matplotlib.dates as mdates, matplotlib.ticker as mt
from matplotlib.patches import Ellipse
df=pd.read_csv("/workspace/tape-growth/cotd/gold_silver.csv",parse_dates=["date"]).set_index("date")
d=df[df.index>="2005-01-01"]
BG="#0d1117"; FG="#e6edf3"; SV="#c0c7d1"; GD="#f2c14e"; YL="#ffd166"; GR="#8b949e"; OR="#f7931a"
plt.rcParams.update({"font.family":"DejaVu Sans","text.color":FG,"axes.labelcolor":FG,"xtick.color":FG,"ytick.color":FG})
fig=plt.figure(figsize=(16,9),dpi=100,facecolor=BG)
ax1=fig.add_axes([0.07,0.50,0.88,0.33],facecolor=BG); ax2=fig.add_axes([0.07,0.12,0.88,0.34],facecolor=BG,sharex=ax1)
fig.text(0.07,0.93,"1 ounce of gold now buys 86 ounces of silver. In January: 44.",fontsize=28,fontweight="bold")
fig.text(0.07,0.885,"The last 3 times this ratio jumped this fast, silver was higher a year later.",fontsize=18,color=GR)
ax1.plot(d.index,d.silver,color=SV,lw=2); ax1.set_yscale("log")
ax1.set_ylabel("Silver price (US$/oz, log)",fontsize=14)
ax1.yaxis.set_major_formatter(mt.FuncFormatter(lambda v,p: f"${v:.0f}"))
ax1.yaxis.set_minor_formatter(mt.NullFormatter())
ax1.set_yticks([5,10,20,40,80])
ax2.plot(d.index,d.ratio,color=GD,lw=1.8)
ax2.set_ylabel("Ounces of silver per\nounce of gold",fontsize=14); ax2.set_ylim(30,140)
for a in (ax1,ax2):
    a.grid(color="#30363d",lw=0.7); a.tick_params(labelsize=13)
    for s in a.spines.values(): s.set_color("#30363d")
plt.setp(ax1.get_xticklabels(),visible=False)
ax2.xaxis.set_major_locator(mdates.YearLocator(2)); ax2.xaxis.set_major_formatter(mdates.DateFormatter("%Y"))
def circ(dt,w,h,label,tx,ty):
    x=mdates.date2num(pd.Timestamp(dt)); y=df.loc[dt,"ratio"]
    ax2.add_patch(Ellipse((x,y),w,h,fill=False,ec=YL,lw=3,zorder=6))
    ax2.annotate(label,(x,y),xytext=(mdates.date2num(pd.Timestamp(tx)),ty),fontsize=13,color=YL,fontweight="bold",ha="center",va="center",arrowprops=dict(arrowstyle="->",color=YL,lw=1.5),zorder=7)
circ("2008-10-17",260,14,"Oct 2008: 84\nsilver +87% a year later","2006-06-01",118)
circ("2011-12-28",260,14,"Dec 2011: 57\nsilver +11% a year later","2015-03-01",38)
circ("2020-03-18",260,16,"Mar 2020: 126\nsilver +124% a year later","2016-06-01",125)
lo=pd.Timestamp("2026-01-26"); ax2.scatter([lo],[df.ratio[lo]],color=FG,s=70,zorder=5)
ax2.annotate("Jan 2026: 44",(lo,df.ratio[lo]),xytext=(-150,-5),textcoords="offset points",fontsize=14,color=FG,fontweight="bold",va="center",arrowprops=dict(arrowstyle="->",color=FG))
last=df.index[-1]; lv=df.ratio.iloc[-1]
ax2.scatter([last],[lv],color=FG,s=90,zorder=5)
ax2.annotate(f"Now: {lv:.0f}",(last,lv),xytext=(-130,45),textcoords="offset points",fontsize=17,fontweight="bold",color=FG,arrowprops=dict(arrowstyle="->",color=FG))
ax1.scatter([last],[df.silver.iloc[-1]],color=FG,s=90,zorder=5)
ax1.annotate(f"Now: ${df.silver.iloc[-1]:.2f}",(last,df.silver.iloc[-1]),xytext=(-260,35),textcoords="offset points",fontsize=15,fontweight="bold",color=FG,arrowprops=dict(arrowstyle="->",color=FG))
mx=df.silver.idxmax(); ax1.annotate(f"Record: ${df.silver.max():.0f} (Jan 2026)",(mx,df.silver.max()),xytext=(-330,-8),textcoords="offset points",fontsize=13.5,color=FG,va="center",arrowprops=dict(arrowstyle="->",color=GR))
fig.text(0.07,0.04,"Chart as of Dec 11, 2026   |   Source: Yahoo Finance, gold (GC=F) and silver (SI=F) futures, daily closes. Ratio = gold price / silver price.",fontsize=12.5,color=GR)
fig.text(0.95,0.04,"The Tape",fontsize=22,fontweight="bold",color=OR,ha="right",alpha=0.9)
fig.savefig("/workspace/the-tape-charts/charts/2026-12-11-cotd-gold-silver-ratio.png",facecolor=BG,dpi=100)
print("ok")
