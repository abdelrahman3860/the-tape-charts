
import pandas as pd, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt, matplotlib.dates as mdates
df=pd.read_csv("/workspace/tape-growth/wrap/brent_20261211.csv",parse_dates=["date"])
df=df[df.date>="2026-01-01"]
plt.rcParams.update({"font.family":"DejaVu Sans"})
fig,ax=plt.subplots(figsize=(16,9),dpi=100)
fig.patch.set_facecolor("#0d1117"); ax.set_facecolor("#0d1117")
ax.plot(df.date,df.close,color="#ffb74d",lw=4)
def mark(d,col,txt,dx,dy):
    r=df[df.date==d].iloc[0]
    ax.scatter([r.date],[r.close],s=260,color=col,zorder=5)
    ax.annotate(txt,(r.date,r.close),xytext=(dx,dy),textcoords="offset points",color=col,fontsize=23,fontweight="bold",arrowprops=dict(arrowstyle="->",color=col,lw=2))
mark("2026-02-27","#b0bec5","Before the Iran war\n$72 (Feb 27)",30,-90)
mark("2026-10-30","#ef5350","Late-October high\n$118 (Oct 30)",-420,-20)
l=df.iloc[-1]
mark(l.date.strftime("%Y-%m-%d"),"#66bb6a",f"Today: \${l.close:.0f}\nlowest since August",-330,-110)
fig.suptitle("Oil has fallen about 30% since late October",color="white",fontsize=36,fontweight="bold",x=0.05,ha="left",y=0.96)
ax.set_title("Brent crude (world oil price), dollars per barrel. It fell about 8% on Friday Dec 11.",color="#cfd8dc",fontsize=21,loc="left",pad=14)
ax.set_ylim(55,130)
ax.tick_params(colors="white",labelsize=20)
for s in ax.spines.values(): s.set_visible(False)
ax.grid(color="#30363d",lw=1)
ax.xaxis.set_major_formatter(mdates.DateFormatter("%b"))
ax.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v,p:f"\${v:,.0f}"))
fig.text(0.05,0.03,"Source: ICE Brent crude futures daily closes via Yahoo Finance. Chart as of Dec 11, 2026, 1 PM PT.",color="#9e9e9e",fontsize=17)
fig.text(0.95,0.03,"The Tape",color="white",alpha=0.6,fontsize=26,fontweight="bold",ha="right")
fig.subplots_adjust(left=0.08,right=0.96,top=0.83,bottom=0.12)
fig.savefig("/workspace/the-tape-charts/charts/2026-12-11-oil-lowest-since-august.png",dpi=100,facecolor=fig.get_facecolor())
