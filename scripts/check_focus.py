"""Structural smoke test for trusted, text-based SVGs. No semantic scoring."""
import json, sys
from pathlib import Path
from xml.etree import ElementTree as ET

def review(spec, path):
    root = ET.parse(path).getroot()
    title = root.findtext('{*}title', '')
    if not title:
        title = next((''.join(t.itertext()) for t in root.findall('.//{*}text')), '')
    body = [''.join(t.itertext()) for t in root.findall('.//{*}text')]
    issues = []
    if not any(w in title for w in spec['question_terms']):
        issues.append('标题缺少原问题的关键词')
    for role, terms in spec['required'].items():
        if not any(w in t for w in terms for t in body):
            issues.append('图中未找到' + role)
    for w in spec.get('unrelated', []):
        if w in title or any(w in t for t in body):
            issues.append('复核跨领域内容：' + w)
    for zone, groups in spec.get('zones', {}).items():
        nodes = [n for n in root.iter() if n.get('id') == zone]
        if len(nodes) != 1:
            issues.append('缺少或重复分组：'+zone)
            continue
        lines = [''.join(n.itertext()) for n in nodes[0].iter()
                 if n.tag.rsplit('}',1)[-1]=='text' and n.get('display')!='none']
        if zone in spec.get('same_line',[]):
            if not any(all(any(w in line for w in terms) for terms in groups) for line in lines):
                issues.append(zone+' 要在同一行呈现主体、期限和证据要求')
            continue
        for terms in groups:
            if not any(word in line for word in terms for line in lines):
                issues.append(zone+' 区域需要复核：'+'/'.join(terms))
    return issues

if __name__ == '__main__':
    spec = json.loads(Path(sys.argv[1]).read_text(encoding='utf8'))
    issues = review(spec, sys.argv[2])
    print('\n'.join(issues) or '关键词初筛通过，仍须核验逻辑与视觉主次')
    sys.exit(int(bool(issues)))
