"""Illustrative data only. Run with Python 3 to rebuild both SVGs."""
from pathlib import Path
from html import escape
D=Path(__file__).parent
ink,muted,hot,rule='#132E39','#496171','#B8401A','#CCD7D6'
A,B,ra,rb=100,120,.10,.30
a,b=round(A*(1-ra)),round(B*(1-rb))
cut=1-a/B
assert a>b and B>A and cut<rb
def label(x,y,t,n=26,c=ink,anchor='start',w=500):
    g.append(f'<text x="{x}" y="{y}" font-size="{n}" fill="{c}" text-anchor="{anchor}" font-weight="{w}">{escape(str(t))}</text>')
def line(x,y,X,Y,c=rule,n=2,dash='none'):
    g.append(f'<path d="M{x} {y} L{X} {Y}" stroke="{c}" stroke-width="{n}" stroke-dasharray="{dash}"/>')
def dot(x,y,c):
    g.append(f'<circle cx="{x}" cy="{y}" r="13" stroke="white" stroke-width="4" fill="{c}"/>')
def begin(key,index,title,desc):
    g.clear()
    g.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="1600" height="900" viewBox="0 0 1600 900" role="img" aria-labelledby="{key}-t {key}-d" font-family="PingFang SC,Microsoft YaHei,Noto Sans CJK SC,sans-serif"><title id="{key}-t">{title}</title><desc id="{key}-d">{desc}</desc><rect width="1600" height="900" fill="#FBFAF6"/>')
    label(88,78,'投放复盘   /   订单质量',24,hot,w=700)
    label(1512,78,'教学假设     0'+str(index)+' / 02',23,muted,'end')
    label(84,166,title,54,w=700)
    line(88,208,1512,208)
def save(key,note):
    line(88,774,1512,774)
    label(88,841,note,26,muted)
    (D/(key+'.svg')).write_text('\n'.join(g+['</svg>']),encoding='utf8')
g=[]
begin('orders',1,f'乙比甲多卖了 {B-A} 单，退货后却少留下 {a-b} 单',f'甲退货 {A-a} 单，剩 {a} 单。乙退货 {B-b} 单，剩 {b} 单。')
L,R=368,1232
def y(v):return 342+(120-v)*9
for x,t in [(L,'支付订单'),(R,'扣除退货后')]:
    label(x,275,t,28,muted,'middle')
    line(x,308,x,720,rule,2,'5 8')
for name,v,u,c in [('甲',A,a,ink),('乙',B,b,hot)]:
    line(L,y(v),R,y(u),c,7)
    for x,k in [(L,v),(R,u)]:dot(x,y(k),c)
    label(L-38,y(v)+13,f'{name}   {v} 单',38,c,'end',700)
    label(R+38,y(u)+13,f'{name}   {u} 单',38,c,w=700)
    label(770,394 if name=="乙" else 630,f'退货 {v-u} 单（{1-u/v:.0%}）',28,c,'middle',600)
save('orders','两组采用相同的退货观察期。每单只计一次，整单退货才扣除。留下的订单数不能直接代表净利润。')
begin('threshold',2,f'乙的退货率降到 {cut:.0%}，就能追平甲',f'固定乙支付订单 {B} 单，退货率从 {rb:.0%} 降至 {cut:.0%}，可多留下 {a-b} 单。')
def X(p):return 210+(p-10)*37
def Y(v):return 298+(108-v)*10
label(90,260,'留下的订单（单）',24,muted)
for v in [108,96,90,84,72]:
    line(210,Y(v),1320,Y(v),ink if v==a else rule,3 if v==a else 1.5)
    label(174,Y(v)+9,v,25,muted,'end')
for p in range(10,41,5):
    label(X(p),708,str(p)+'%',25,muted,'middle')
label(1510,708,'乙退货率',24,muted,'end')
label(1350,Y(a)+10,'甲  90 单',28,ink,w=700)
line(X(10),Y(B*.9),X(40),Y(B*.6),hot,6)
for p,v,t in [(25,a,'追平'),(30,b,'当前')]:
    x,y0=X(p),Y(v)
    line(x,y0,x,662,hot,2,'6 6')
    dot(x,y0,hot)
    label(x+24,y0-16,t,26,hot,w=700)
label(1350,666,'乙',26,hot,w=700)
save('threshold','甲固定留下 90 单，乙固定支付 120 单。乙最多可退 30 单，比当前少退 6 单，退货率需降低 5 个百分点。')
