import json, os, re
W = re.compile(r'[^\W_]+')
def w(s): return W.findall(s)
def n(s): return [x for x in w(s) if x != 'I' and x[0].isupper()]
M = {'happy': 'yay', 'sad': 'sorry', 'tired': 'rest', 'anxious': 'breathe', 'angry': 'vent', 'excited': 'woohoo', 'lonely': 'company', 'bored': 'game'}
i = [f for f in os.listdir('/input') if f.endswith('.in')][0]
d = json.load(open('/input/' + i))
h = d['history']
u = [x[6:] for x in h if x.startswith('user: ')]
m = {x.lower() for x in w(d['message']) if len(x) > 2}
b = []
for l in u:
    if any(len(x) > 2 and x.lower() in m for x in w(l)):
        for x in n(l):
            if x not in b: b.append(x)
o = M[d['mood']]
r = d['name'] + ', ' + o + '!' + (' I remember ' + ' and '.join(b) + '.' if b else '')
c = [x[11:] for x in h if x.startswith('companion: ')]
if c and [x.lower() for x in w(r)] == [x.lower() for x in w(c[-1])]: r += ' again'
open('/output/' + i[:-3] + '.out', 'w').write(json.dumps({'reply': r, 'remember': sorted(set(n(d['message'])))}, ensure_ascii=False) + '\n')
