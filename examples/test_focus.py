"""Regression cases. Run python3 -B examples/test_focus.py from the skill root."""
import json, sys
from pathlib import Path
here = Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent/'scripts'))
from check_focus import review
spec = json.loads((here/'safety-focus.json').read_text())
assert not review(spec,here/'safety.svg')
assert any('采购' in issue for issue in review(spec,here/'mandate.svg'))
assert review(spec,here/'privacy.svg')  # describes flows, not composition risk
# Integer answers 0..10. Exact means, known membership, identical question.
def possible(total10=None,total9=None):
    return {x for x in range(11) for s in range(91)
            if (total10 is None or s+x==total10) and (total9 is None or s==total9)}
assert len(possible(70,None))==len(possible(None,63))==11
assert possible(70,63)=={7}
print('3 diagram fixtures and 3 disclosure checks passed')
