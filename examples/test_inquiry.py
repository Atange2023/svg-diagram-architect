"""Check selected structural regressions, not tone or real vendor behavior."""
from pathlib import Path
import sys,json,tempfile
base=Path(__file__).resolve().parent
sys.path.insert(0,str(base.parent/'scripts'))
from check_focus import review
spec=json.loads((base/'inquiry.json').read_text())
src=base/'inquiry.svg'
assert not review(spec,src),review(spec,src)
for name in ['accountability','safety','mandate','privacy']:
    assert review(spec,base/(name+'.svg'))
with tempfile.TemporaryDirectory() as tmp:
    for phrase,zone in [('厂商','owner'),('误拦','trial'),('漏放','trial'),('联锁','precedent'),('假设','contrast')]:
        changed=Path(tmp)/'change.svg'
        changed.write_text(src.read_text().replace(phrase,'…'))
        assert any(zone in s for s in review(spec,changed)),phrase
print("Five diagrams and five omission cases passed")
