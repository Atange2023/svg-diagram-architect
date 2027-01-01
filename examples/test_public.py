"""Run with python3 -B examples/test_public.py. Only these fixtures are checked."""
import json, sys, tempfile
from pathlib import Path
from xml.etree import ElementTree as ET
from fractions import Fraction
base = Path(__file__).resolve().parent
sys.path.insert(0,str(base.parent/'scripts'))
from check_focus import review
spec=json.loads((base/'public-focus.json').read_text())
diagram=base/'accountability.svg'
assert not review(spec,diagram), review(spec,diagram)
for name in ['privacy','safety','mandate']:
    assert review(spec,base/(name+'.svg'))
# Same total text but the actor is relegated to the footer.
with tempfile.TemporaryDirectory() as td:
    changed=Path(td)/'changed.svg'
    for zone in spec['zones']:
        tree=ET.parse(diagram)
        node=tree.find(".//*[@id='"+zone+"']")
        node.set('id','footnote')
        tree.write(changed,encoding='utf-8')
        assert any(zone in s for s in review(spec,changed))
    for old,new,zone in [('大模型厂商，','管理者，','headline'),('公开三项证据','加强风险管理','demand'),('上线前','适时','demand'),('员工','对象','stake')]:
        raw=diagram.read_text()
        assert old in raw
        changed.write_text(raw.replace(old,new))
        assert any(zone in s for s in review(spec,changed))
def margin(speed, stop):
    return Fraction(spec['stress']['base'], speed)-stop
s=spec['stress']
chart=''.join(ET.parse(diagram).find(".//*[@id='scenario']").itertext())
for speed in [1,s['speed']]:
    delta=margin(speed,s['stop'])
    assert ('早' if delta>0 else '晚')+' '+str(abs(delta))+' '+s['unit'] in chart
assert margin(10,1)==0 and margin(10,Fraction(1,2))>0
print('4 diagram fixtures, 5 zone removals, 4 copy mutations and 4 timing checks passed')
