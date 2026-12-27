"""Read the 18 dots and four curves of Figure 5 in Jones et al. 2026 off the PDF.   python3 figure_paths.py paper.pdf   (needs PyMuPDF; the PDF isn't in this repo)
Writes ../data/aeci_paths.json. The scale comes from the axis labels."""
import fitz, json, pathlib, sys
p=fitz.open(sys.argv[1])[13]; D=p.get_drawings()
X=lambda x: 2024+(x-118.0294)/((410.3+390.7)/2-118.0294)*7      # label centres
Y=lambda y: 400-(y-154.1192)/(296.5198-154.1192)*250
def path(g):
    out=[]
    for it in g["items"]:
        if it[0]=="l": out+= [it[1],it[2]] if not out else [it[2]]
        elif it[0]=="c":
            a,b,c,d=it[1:]
            for k in range(0 if not out else 1,9):
                t=k/8; out.append(fitz.Point(*[(1-t)**3*a[i]+3*(1-t)**2*t*b[i]+3*(1-t)*t*t*c[i]+t**3*d[i] for i in (0,1)]))
    return [[round(X(q.x),3),round(Y(q.y),1)] for q in out]
dots=[]
for g in D[31:]:
    r=g["rect"]
    if len(g["items"])==8 and 2.5<r.width<4 and g.get("fill"): dots.append([round(X((r.x0+r.x1)/2),3),round(Y((r.y0+r.y1)/2),1)])
curves={k:path(D[i]) for k,i in {"0.1":23,"0.25":24,"0.5":25,"1":26}.items()}
print(len(dots),dots); [print(k,len(v),v[0],v[-1],v[:3]) for k,v in curves.items()]
json.dump({"source":"Jones et al. 2026, Anthropic Institute Working Paper 2026-04, Figure 5, page 14, read off the drawing","unit":"AECI points, by date","dots":dots,"curves":curves},open(pathlib.Path(__file__).resolve().parent.parent / "data/aeci_paths.json", "w"))
