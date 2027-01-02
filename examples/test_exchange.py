"""Check a teaching scenario, not real preferences, image semantics or model quality."""
from itertools import permutations

wants = {'教师':'复测', '店长':'诊断', '内训师':'现场'}
offers = {'教师':{'诊断'}, '店长':{'现场'}, '内训师':{'复测'}}

def cycles(resources, size):
    # Each participant offers to the next; no payment or other edges in this toy model.
    for order in permutations(resources, size):
        if all(wants[b] in resources[a] for a,b in zip(order, order[1:]+order[:1])):
            yield order

assert not list(cycles(offers, 2))
assert ('教师','店长','内训师') in cycles(offers, 3)
assert not list(cycles({**offers,'内训师':set()}, 3))
assert ('教师','店长') in cycles({**offers,'店长':{'现场','复测'}}, 2)
print('Four exchange counterfactual checks passed')
