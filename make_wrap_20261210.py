
import pandas as pd, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt, matplotlib.dates as mdates
df=pd.read_csv("/workspace/tape-growth/wrap/spx_daily_20261210.csv",parse_dates=["date"])
df=df[df.date>="2026-06-01"]
plt.rcParams.update({"font.family":"DejaVu Sans"})
fig,ax=plt.subplots(figsize=(16,9),dpi=100)
fig.patch.set_facecolor("#0d1117"); ax.set_facecolor("#0d1117")
ax.plot(df.date,df.close,color="#4fc3f7",lw=4)
m=df.loc[df.close.idxmax()]; l=df.iloc[-1]
ax.scatter([m.date],[m.close],s=260,color="#66bb6a",zorder=5)
ax.annotate(f"Record: {m.close:,.0f}\n{m.date:%b %-d}",(m.date,m.close),xytext=(-330,10),textcoords="offset points",color="#66bb6a",fontsize=24,fontweight="bold",arrowprops=dict(arrowstyle="->",color="#66bb6a",lw=2))
ax.scatter([l.date],[l.close],s=260,color="#ef5350",zorder=5)
ax.annotate(f"Today: {l.close:,.0f}\n-2.9% in one day",(l.date,l.close),xytext=(-330,-40),textcoords="offset points",color="#ef5350",fontsize=24,fontweight="bold",arrowprops=dict(arrowstyle="->",color="#ef5350",lw=2))
fig.suptitle("The S&P 500 is now about 10% below its record",color="white",fontsize=36,fontweight="bold",x=0.05,ha="left",y=0.96)
ax.set_title("Daily closing level. Thursday Dec 10, 2026 was its 3rd-worst day of the past year.",color="#cfd8dc",fontsize=22,loc="left",pad=14)
ax.set_ylim(df.close.min()-80, 8050)
ax.tick_params(colors="white",labelsize=20)
for s in ax.spines.values(): s.set_visible(False)
ax.grid(color="#30363d",lw=1)
ax.xaxis.set_major_formatter(mdates.DateFormatter("%b"))
ax.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v,p:f"{v:,.0f}"))
fig.text(0.05,0.03,"Source: S&P 500 daily closes, S&P Dow Jones Indices via Yahoo Finance. Chart as of Dec 10, 2026.",color="#9e9e9e",fontsize=17)
fig.text(0.95,0.03,"The Tape",color="white",alpha=0.6,fontsize=26,fontweight="bold",ha="right")
fig.subplots_adjust(left=0.08,right=0.96,top=0.83,bottom=0.12)
fig.savefig("/workspace/the-tape-charts/charts/2026-12-10-sp500-10pct-below-record.png",dpi=100,facecolor=fig.get_facecolor())
