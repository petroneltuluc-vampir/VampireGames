import sys; sys.path.insert(0,sys.path[0]); from ed import Ed; e=Ed()
e.r("""  return !HO && p.y < 3 && [[1, 0], [-1, 0], [0, 1], [0, -1]].every(([u, v]) => [3, 6, 9, 12, 15].some(d => hAt(p.x + u * d, p.z + v * d))) && !ahead(p, field(places().home.x, places().home.z), 0);
}""","""  const D = [[1, 0], [-1, 0], [0, 1], [0, -1]]; if (HO || p.y > 3 || !D.every(([u, v]) => [3, 6, 9, 12, 15].some(d => hAt(p.x + u * d, p.z + v * d)))) return false; const Q = [[0, 0]], was = new Set([0]);
  for (let i = 0; i < Q.length; i++) { const [a, b] = Q[i]; if (Math.max(Math.abs(a), Math.abs(b)) > 11) return false; for (const [u, v] of D) { const x = a + u, z = b + v, k = x * 100 + z; if (!was.has(k) && !hAt(p.x + x * 1.4, p.z + z * 1.4)) { was.add(k); Q.push([x, z]); } } }
  return true;
}""")
e.done()
