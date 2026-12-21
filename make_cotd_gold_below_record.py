import pandas as pd, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt, matplotlib.dates as mdates, matplotlib.ticker as mt
from matplotlib.patches import Ellipse
g=pd.read_csv("gold.csv",parse_dates=["date"]).set_index("date").close
g=g[g.index<"2026-12-21"]
ath=g.cummax(); dd=(g/ath-1)*100
d=g[g.index>="2005-01-01"]; ddd=dd[dd.index>="2005-01-01"]
BG="#0d1117"; FG="#e6edf3"; GD="#f2c14e"; YL="#ffd166"; GR="#8b949e"; OR="#f7931a"; RD="#f07178"
plt.rcParams.update({"font.family":"DejaVu Sans","text.color":FG,"axes.labelcolor":FG,"xtick.color":FG,"ytick.color":FG})
fig=plt.figure(figsize=(16,9),dpi=100,facecolor=BG)
ax1=fig.add_axes([0.07,0.52,0.88,0.31],facecolor=BG)
ax2=fig.add_axes([0.07,0.12,0.88,0.33],facecolor=BG,sharex=ax1)
fig.text(0.07,0.93,"Gold is 31% below its January record",fontsize=30,fontweight="bold")
fig.text(0.07,0.885,"Only the 3rd time since 2005 that gold futures closed 25%+ under a record. The first two ended very differently.",fontsize=17,color=GR)
ax1.plot(d.index,d,color=GD,lw=2)
ax1.plot(d.index,ath[d.index],color=GR,lw=1.2,ls="--",alpha=0.8)
ax1.set_ylabel("Gold futures\n(US$ per ounce)",fontsize=14)
ax1.yaxis.set_major_formatter(mt.FuncFormatter(lambda v,p: f"${v:,.0f}"))
ax1.text(pd.Timestamp("2005-03-01"),5600,"",fontsize=1)
ax1.annotate("January 2026 record: $5,318",(pd.Timestamp("2026-01-29"),5318.4),xytext=(-330,10),textcoords="offset points",fontsize=13.5,color=GR,va="center",arrowprops=dict(arrowstyle="->",color=GR))
ax1.annotate("Aug 2011 peak: $1,889",(pd.Timestamp("2011-08-22"),1888.7),xytext=(-40,45),textcoords="offset points",fontsize=12.5,color=GR,ha="center",arrowprops=dict(arrowstyle="->",color=GR))
last=d.index[-1]
ax1.scatter([last],[d.iloc[-1]],color=FG,s=90,zorder=5)
ax1.annotate(f"Dec 18: ${d.iloc[-1]:,.0f}",(last,d.iloc[-1]),xytext=(-200,-10),textcoords="offset points",fontsize=16,fontweight="bold",color=FG,ha="right",va="center",arrowprops=dict(arrowstyle="->",color=FG))
ax2.plot(ddd.index,ddd,color=RD,lw=1.6)
ax2.axhline(-25,color=YL,lw=1.2,ls=":")
ax2.text(pd.Timestamp("2005-02-01"),-23.6,"-25% below record",fontsize=12,color=YL)
ax2.fill_between(ddd.index,ddd,-25,where=ddd<=-25,color=YL,alpha=0.25)
ax2.set_ylabel("How far below\nthe record (%)",fontsize=14)
ax2.set_ylim(-50,4)
ax2.yaxis.set_major_formatter(mt.FuncFormatter(lambda v,p: f"{v:.0f}%"))
for a in (ax1,ax2):
    a.grid(color="#30363d",lw=0.7); a.tick_params(labelsize=13)
    for s in a.spines.values(): s.set_color("#30363d")
plt.setp(ax1.get_xticklabels(),visible=False)
ax2.xaxis.set_major_locator(mdates.YearLocator(2)); ax2.xaxis.set_major_formatter(mdates.DateFormatter("%Y"))
def circ(dt,label,tx,ty):
    x=mdates.date2num(pd.Timestamp(dt)); y=dd[pd.Timestamp(dt)]
    ax2.add_patch(Ellipse((x,y),300,7,fill=False,ec=YL,lw=3,zorder=6))
    ax2.annotate(label,(x,y),xytext=(mdates.date2num(pd.Timestamp(tx)),ty),fontsize=13,color=YL,fontweight="bold",ha="center",va="center",arrowprops=dict(arrowstyle="->",color=YL,lw=1.5),zorder=7)
circ("2008-09-11","Sep 2008: -26%\n+36% one year later","2007-02-01",-40)
x=mdates.date2num(pd.Timestamp("2013-04-15")); ax2.add_patch(Ellipse((x,dd[pd.Timestamp("2013-04-15")]),300,7,fill=False,ec=YL,lw=3,zorder=6))
ax2.text(pd.Timestamp("2017-06-01"),-9,"Apr 2013 (circled): -28%\n-4% one year later,\nold high not back until 2020",fontsize=13,color=YL,fontweight="bold",ha="center",va="center",zorder=7)
# 2015 low marker
lo=pd.Timestamp("2015-12-17")
ax2.annotate("Dec 2015 low: -44%",(lo,dd[lo]),xytext=(mdates.date2num(pd.Timestamp("2018-03-01")),-45),fontsize=12,color=GR,ha="center",arrowprops=dict(arrowstyle="->",color=GR))
circ("2026-12-18","Now: -31%","2024-03-01",-12)
ax2.scatter([last],[dd.iloc[-1]],color=FG,s=80,zorder=7)
fig.text(0.07,0.04,"Chart as of Dec 18, 2026   |   Source: Yahoo Finance, gold futures (GC=F) daily closes. Record = highest close so far.",fontsize=12.5,color=GR)
fig.text(0.95,0.04,"The Tape",fontsize=22,fontweight="bold",color=OR,ha="right",alpha=0.9)
fig.savefig("/workspace/the-tape-charts/charts/2026-12-21-cotd-gold-below-record.png",facecolor=BG,dpi=100)
print("ok", dd.iloc[-1])
