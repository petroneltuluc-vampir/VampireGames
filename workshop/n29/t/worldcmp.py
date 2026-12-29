import json, sys
A, B = {}, {}
for f in sys.argv[1].split(','): A.update(json.load(open(f)))
for f in sys.argv[2].split(','): B.update(json.load(open(f)))
for t in B:
    a, b = A.get(t), B[t]
    if not a: print(t, 'only in new'); continue
    d = [k for k in b if a.get(k) != b[k]]; print(t, 'the same' if not d else 'DIFFERENT: ' + ', '.join(f'{k} {a.get(k)} -> {b[k]}' for k in d)[:700], '| things', b['meshes'], 'triangles', b['triangles'])
