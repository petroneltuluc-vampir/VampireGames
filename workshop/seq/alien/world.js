// the alien forest: two bases with a flag each, and three wide bright paths from one to the other. LANES: how far each path swings out
const TEAMS = [{ name: 'Orange', col: '#ff8a2a', x: -265, z: 0 }, { name: 'Blue', col: '#36a2ff', x: 265, z: 0 }], LANES = [0, 165, -165], LANE_W = 9;
const laneZ = (A, x) => A * Math.cos(clamp(x / 265, -1, 1) * Math.PI / 2);
const laneDist = (x, z) => { if (Math.abs(x) > 265) return Math.hypot(Math.abs(x) - 265, z); const w = x / 265 * Math.PI / 2; return Math.min(...LANES.map(A => Math.abs(z - A * Math.cos(w)) / Math.hypot(1, A / 265 * Math.PI / 2 * Math.sin(w)))); }; // how far the middle of the nearest path is
const DOME_R = 38; // three crossing arches in the middle of the world
