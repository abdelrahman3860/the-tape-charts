import json, datetime, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
def closes(s):
    d=json.load(open(f"y_{s}.json"))["chart"]["result"][0]
    return {str(datetime.datetime.fromtimestamp(t,datetime.UTC).date()):x for t,x in zip(d["timestamp"],d["indicators"]["quote"][0]["close"])}
items=[("Oil (Brent)","BZ%3DF"),("Silver","SI%3DF"),("Dow","%5EDJI"),("S&P 500","%5EGSPC"),("Nasdaq","%5EIXIC"),("Gold","GC%3DF"),("Bitcoin","BTC-USD")]
rows=[]
for n,s in items:
    m=closes(s); a=m["2026-12-04"]; b=m["2026-12-11"]
    rows.append((n,a,b,(b/a-1)*100))
rows.sort(key=lambda r:r[3])
for r in rows: print(r[0], round(r[1],2), round(r[2],2), round(r[3],2))
plt.rcParams.update({"font.family":"DejaVu Sans"})
fig,ax=plt.subplots(figsize=(16,9),dpi=100)
fig.patch.set_facecolor("#0d1117"); ax.set_facecolor("#0d1117")
names=[r[0] for r in rows]; vals=[r[3] for r in rows]
cols=["#ef5350" if v<0 else "#66bb6a" for v in vals]
bars=ax.barh(names,vals,color=cols,height=0.62)
for b,v in zip(bars,vals):
    ax.text(v-0.25 if v<0 else v+0.25, b.get_y()+b.get_height()/2, f"{v:+.1f}%", va="center", ha="right" if v<0 else "left", color="white", fontsize=26, fontweight="bold")
ax.axvline(0,color="white",lw=2)
ax.set_xlim(-10.5,6.5)
fig.suptitle("This week: oil and stocks fell, Bitcoin rose",color="white",fontsize=38,fontweight="bold",x=0.05,ha="left",y=0.96)
ax.set_title("Change from Friday Dec 4 close to Friday Dec 11 close, in percent.",color="#cfd8dc",fontsize=22,loc="left",pad=16)
ax.tick_params(colors="white",labelsize=26)
ax.tick_params(axis="x",labelsize=20)
for s in ax.spines.values(): s.set_visible(False)
ax.grid(axis="x",color="#30363d",lw=1)
ax.xaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v,p:f"{v:+.0f}%" if v else "0%"))
fig.text(0.05,0.03,"Source: Daily closes via Yahoo Finance (Brent BZ=F, silver SI=F, gold GC=F, BTC-USD, index closes).",color="#9e9e9e",fontsize=17)
fig.text(0.95,0.03,"The Tape",color="white",alpha=0.6,fontsize=26,fontweight="bold",ha="right")
fig.subplots_adjust(left=0.16,right=0.96,top=0.83,bottom=0.11)
fig.savefig("/workspace/the-tape-charts/charts/2026-12-12-week-review.png",dpi=100,facecolor=fig.get_facecolor())
