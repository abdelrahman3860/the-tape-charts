
import pandas as pd, requests, io, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Ellipse
exec(open('/workspace/tape-growth/cotd_scan.py').read().split('out={}')[0])
t=requests.get("https://www.sca.isr.umich.edu/files/tbmics.csv",timeout=30).text
m=pd.read_csv(io.StringIO(t)); m.columns=[c.strip() for c in m.columns]
m["date"]=pd.to_datetime(m.iloc[:,0].astype(str)+" "+m.iloc[:,1].astype(str),format="%B %Y")
s=m.set_index("date").iloc[:,-1].astype(float); s=s[s.index>="1978-01-01"]
s.to_csv("/workspace/the-tape-charts/umich_sentiment.csv")
sp=yh("^GSPC"); spm=sp.resample("ME").last(); spm=spm[spm.index>="1978-01-01"]
spm.to_csv("/workspace/the-tape-charts/sp500_monthly.csv")
BG="#0b0f14"; FG="#f2f5f8"; GRID="#2a3440"; ACC="#ffb000"; RED="#ff4d4f"; BLUE="#4aa3ff"
plt.rcParams.update({"font.family":"DejaVu Sans","text.color":FG,"axes.labelcolor":FG,"xtick.color":FG,"ytick.color":FG,"axes.edgecolor":GRID})
fig,(a1,a2)=plt.subplots(2,1,figsize=(16,9),dpi=100,facecolor=BG,sharex=True,gridspec_kw={"height_ratios":[1.1,1]})
fig.subplots_adjust(left=0.07,right=0.95,top=0.83,bottom=0.1,hspace=0.12)
for a in (a1,a2):
    a.set_facecolor(BG); a.grid(axis="y",color=GRID,lw=0.8); a.set_axisbelow(True)
    for k in ("top","right"): a.spines[k].set_visible(False)
    a.tick_params(labelsize=14)
a1.plot(spm.index,spm.values,color=BLUE,lw=2.6); a1.set_yscale("log")
a1.set_yticks([100,300,1000,3000,7000]); a1.set_yticklabels(["100","300","1,000","3,000","7,000"])
a1.set_ylabel("S&P 500 (log scale)",fontsize=14)
a2.plot(s.index,s.values,color=ACC,lw=2.2)
a2.set_ylabel("Consumer mood index",fontsize=14); a2.set_ylim(28,120)
lows=[("1980-05-01","May 1980"),("2008-11-01","Nov 2008"),("2022-06-01","Jun 2022"),("2026-05-01","May 2026")]
for d,lab in lows:
    d=pd.Timestamp(d); v=s[d]
    a2.add_patch(Ellipse((d,v),width=pd.Timedelta(days=900),height=12,fill=False,ec=RED,lw=2.6,zorder=5))
    if d.year<2026:
        a2.annotate(f"{lab}: {v:.1f}",(d,v),xytext=(0,-30),textcoords="offset points",ha="center",bbox=dict(boxstyle="square,pad=0.1",fc=BG,ec="none"),color="#ff8d8f",fontsize=13,fontweight="bold")
    a1.axvline(d,color=RED,lw=1.2,ls="--",alpha=0.7)
cur=s.index[-1]; cv=s.iloc[-1]
a2.set_xlim(pd.Timestamp("1976-06-01"),pd.Timestamp("2033-06-01"))
a2.scatter([cur],[cv],s=120,color=FG,zorder=6)
a2.annotate(f"Now ({cur:%b %Y}):\n{cv:.1f}\n\nRecord low\n(May 2026): {s['2026-05-01']:.1f}",(cur,cv),xytext=(22,48),textcoords="offset points",ha="left",va="center",color=FG,fontsize=14,fontweight="bold",bbox=dict(boxstyle="round,pad=0.35",fc=BG,ec=FG,lw=1),arrowprops=dict(arrowstyle="-",color=FG,lw=1.2),zorder=7)
a1.text(0.01,0.93,"Red lines = past mood lows. S&P 500 a year later: 1980 +19%, 2008 +22%, 2022 +18%",transform=a1.transAxes,fontsize=14,color="#ff8d8f",fontweight="bold")
fig.text(0.07,0.93,"Americans feel worse about money than almost ever",fontsize=30,fontweight="bold",color=FG)
fig.text(0.07,0.875,"Only 7 months since 1952 were gloomier than now. 5 of them came in 2026.",fontsize=18,color="#b8c2cc")
fig.text(0.07,0.03,f"Chart as of Dec 8, 2026.  Source: University of Michigan Surveys of Consumers (monthly since 1978); S&P 500 via Yahoo Finance.",fontsize=12,color="#8a96a3")
fig.text(0.95,0.03,"The Tape",fontsize=20,fontweight="bold",color="#5c6873",ha="right")
fig.savefig("/workspace/the-tape-charts/charts/2026-12-08-cotd-consumer-mood.png",facecolor=BG)
print(s.tail(2))
