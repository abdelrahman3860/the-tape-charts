import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
plt.rcParams.update({"font.family":"DejaVu Sans"})
fig=plt.figure(figsize=(16,9),dpi=100)
fig.patch.set_facecolor("#0d1117")
ax=fig.add_axes([0,0,1,1]); ax.set_xlim(0,1600); ax.set_ylim(900,0); ax.axis("off")
ax.text(50,70,"The week ahead: Dec 14 to 18",color="white",fontsize=40,fontweight="bold",va="center")
ax.text(50,125,"Big events that could hit your wallet. Times are Pacific (PT).",color="#cfd8dc",fontsize=22,va="center")
days=[("MON 14",[("All day",["G20 summit at","Trump's FL resort"]),("TBA",["Hearing on firing","Fed's Lisa Cook"]),("2:30 PM",["Senate farm bill","vote (food stamps)"])]),
("TUE 15",[("5:30 AM",["Wholesale prices"]),("Evening",["Trump and Xi","dinner"]),("Why",["Trade truce","ends Jan 10"])]),
("WED 16",[("5:30 AM",["Store spending","(retail sales)"]),("After close",["Lennar","(homebuilder)"])]),
("THU 17",[("5:30 AM",["New homes started"]),("Senate",["Lutnick questioned","on chips to China"]),("After close",["Micron, Nike"])]),
("FRI 18",[("Before open",["Carnival"]),("Congress",["Last scheduled","day before","the holidays"])])]
w=290; gap=12; x0=50
hl={"TUE 15":"#f9a825","MON 14":"#ef5350"}
for i,(d,items) in enumerate(days):
    x=x0+i*(w+gap)
    col=hl.get(d,"#42a5f5")
    ax.add_patch(FancyBboxPatch((x,175),w,610,boxstyle="round,pad=0,rounding_size=18",fc="#161b22",ec=col,lw=3))
    ax.add_patch(FancyBboxPatch((x,175),w,80,boxstyle="round,pad=0,rounding_size=18",fc=col,ec=col))
    ax.text(x+w/2,215,d,color="#0d1117",fontsize=30,fontweight="bold",ha="center",va="center")
    y=285
    for t,lines in items:
        ax.text(x+18,y,t,color=col,fontsize=19,fontweight="bold",va="top"); y+=34
        for l in lines:
            ax.text(x+18,y,l,color="white",fontsize=20,va="top"); y+=32
        y+=30
ax.text(50,825,"Red = Fed independence test.  Yellow = U.S.-China trade.",color="#cfd8dc",fontsize=19)
ax.text(50,870,"Source: BLS, Census, CBS News, USA Today, Senate schedule, company calendars (TradeDeck). As of Dec 13, 2026.",color="#9e9e9e",fontsize=16)
ax.text(1550,850,"The Tape",color="white",alpha=0.6,fontsize=28,fontweight="bold",ha="right")
fig.savefig("/workspace/the-tape-charts/charts/2026-12-13-week-ahead.png",dpi=100,facecolor=fig.get_facecolor())
