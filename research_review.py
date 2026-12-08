"""Secondary calculations on published football results; no model retraining."""
from pathlib import Path
import csv,json,math
from collections import defaultdict
from statistics import mean
ROOT=Path(__file__).resolve().parent
def analyse(source):
    records=source["table_results"]; leagues=defaultdict(list)
    for r in records:
        leagues[r["league"]].append(r)
    comparisons=[]
    for name,rows in leagues.items():
        if len(rows)!=7 or len({r["model"] for r in rows})!=7:raise ValueError("Incomplete league table")
        a=max(rows,key=lambda r:r["accuracy_percent"]);b=min(rows,key=lambda r:r["points_rmse"])
        comparisons.append({"league":name,"accuracy_winner":a["model"],"accuracy_percent":a["accuracy_percent"],
          "rmse_winner":b["model"],"points_rmse":b["points_rmse"],"same_winner":a["model"]==b["model"]})
    teams=sorted(source["figure2"],key=lambda r:r["rank"])
    if [r["rank"] for r in teams]!=list(range(1,21)) or len({r["team"] for r in teams})!=20:raise ValueError("Invalid team table")
    errors=[r["predicted"]-r["actual"] for r in teams]
    bands=[]
    for start,stop in [(0,5),(5,10),(10,15),(15,20)]:
        v=errors[start:stop];bands.append({"ranks":f"{start+1}–{stop}","mean_signed_error":mean(v),"mae":mean(map(abs,v))})
    matrix=source["figure3"]["matrix"]
    if len(matrix)!=3 or any(len(row)!=3 or any(type(x)!=int or x<0 for x in row) for row in matrix):raise ValueError("Invalid confusion matrix")
    total=sum(map(sum,matrix));correct=sum(matrix[i][i] for i in range(3))
    cls=[]
    for i,label in enumerate(source["figure3"]["labels"]):
        tp=matrix[i][i];support=sum(matrix[i]);predicted=sum(row[i] for row in matrix)
        cls.append({"label":label,"support":support,"predicted":predicted,"recall":tp/support,"precision":tp/predicted})
    return {"league_comparisons":comparisons,"table_rmse":math.sqrt(mean(e*e for e in errors)),
        "table_mae":mean(map(abs,errors)),"table_mean_signed_error":mean(errors),
        "rank_bands":bands,"actual_total":sum(r["actual"] for r in teams),"predicted_total":sum(r["predicted"] for r in teams),
        "figure3_accuracy":correct/total,"figure3_n":total,"figure3_classes":cls}
def render(source,summary,out):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.ticker import PercentFormatter
    bg="#f1eee7";ink="#202d36";rust="#bd542f";blue="#356585"
    fig=plt.figure(figsize=(12,8),facecolor=bg)
    fig.text(.07,.94,"RESEARCH NOTES   /   PUBLISHED RESULTS",fontsize=12,color=rust,weight="bold",family="serif")
    fig.text(.07,.865,"The score depends on what is being measured",fontsize=24,color=ink,weight="bold",family="serif")
    fig.text(.07,.81,"Secondary calculations from Chazan-Pantzalis & Tjortjis, Tables 1–4 and Figures 2–3.",fontsize=11,color=ink)
    ax=fig.add_axes([.09,.29,.52,.43],facecolor=bg)
    teams=sorted(source["figure2"],key=lambda r:r["rank"]);e=[r["predicted"]-r["actual"] for r in teams]
    ax.bar(range(1,21),e,color=[rust if x>0 else blue for x in e],width=.75)
    ax.axhline(0,color=ink,lw=1);ax.set_xticks([1,5,10,15,20]);ax.set(xlabel="Actual La Liga finishing position",ylabel="Predicted minus actual points")
    ax.set_title("A.  Error across the 2018–19 league table",loc="left",fontsize=13,weight="bold",color=ink)
    ax.grid(axis="y",alpha=.18);ax.set_axisbelow(True);ax.spines[["top","right"]].set_visible(False)
    ax2=fig.add_axes([.69,.29,.24,.43],facecolor=bg)
    rows=summary["figure3_classes"]
    ax2.bar(range(3),[r["recall"] for r in rows],color=blue,width=.55)
    ax2.set_xticks(range(3),[r["label"] for r in rows]);ax2.set_ylim(0,1.08);ax2.yaxis.set_major_formatter(PercentFormatter(1))
    for i,r in enumerate(rows):ax2.text(i,r["recall"]+.025,f'{r["recall"]:.0%}',ha="center",fontsize=11,color=ink)
    ax2.set(xlabel="Published class label",ylabel="Recall")
    ax2.set_title("B.  In-season class recall",loc="left",fontsize=13,weight="bold",color=ink)
    ax2.grid(axis="y",alpha=.18);ax2.set_axisbelow(True);ax2.spines[["top","right"]].set_visible(False)
    fig.text(.09,.17,f'Bottom five: {summary["rank_bands"][-1]["mean_signed_error"]:+.1f} points on average.\nTop five: {summary["rank_bands"][0]["mean_signed_error"]:+.1f} points on average.',fontsize=12,color=ink,linespacing=1.5)
    fig.text(.69,.17,f'Overall accuracy: {summary["figure3_accuracy"]:.1%}\n{summary["figure3_n"]} matches',fontsize=12,color=ink,linespacing=1.5)
    fig.text(.07,.06,"Panels describe different experiments and horizons. They are not a reproduction of the original models.",fontsize=10,color=ink)
    fig.savefig(out/"research_results.png",dpi=160);plt.close(fig)
    fig=plt.figure(figsize=(12,5.4),facecolor="#fff")
    fig.text(.07,.93,"FORECAST DESIGN",fontsize=11,color=rust,weight="bold",family="serif")
    fig.text(.07,.84,"The information cutoff defines the question",fontsize=24,color=ink,weight="bold",family="serif")
    ax=fig.add_axes([.08,.23,.85,.46]);ax.set_xlim(0,11.3);ax.set_ylim(0,3);ax.axis("off")
    for y,label,cut,tail in [(2.35,"Pre-season",3,"Full future season"),(1.4,"In-season",5,"Remaining matches"),(.45,"Retrospective",8.4,"Describe completed period")]:
        ax.text(0,y,label,va="center",weight="bold",fontsize=12,color=ink)
        ax.plot([2,cut],[y,y],color=blue,lw=12,solid_capstyle="butt")
        if cut<8.4:ax.plot([cut,8.4],[y,y],color="#d6d4ce",lw=12,solid_capstyle="butt")
        ax.scatter([cut],[y],marker="D",s=70,color=rust,zorder=5)
        ax.text(8.55,y,tail,va="center",fontsize=9,color=ink)
    fig.text(.08,.11,"Blue: observations available by cutoff. Diamond: decision time. Grey: future outcomes.",fontsize=11,color=ink)
    fig.text(.08,.06,"Illustrative timeline, not to scale. Retrospective association is not a future forecast.",fontsize=10,color=ink)
    fig.savefig(out/"forecast_design.png",dpi=160);plt.close(fig)
def run():
    source=json.loads((ROOT/"data/published_results.json").read_text());summary=analyse(source)
    with (ROOT/"data/evidence_matrix.csv").open() as f:rows=list(csv.DictReader(f))
    assert len(rows)==len({r["id"] for r in rows})==5
    out=ROOT/"results";out.mkdir(exist_ok=True)
    (out/"research_summary.json").write_text(json.dumps(summary,indent=2)+"\n")
    print("RESEARCH_SUMMARY "+json.dumps(summary),flush=True)
    render(source,summary,out)
if __name__=="__main__":run()
