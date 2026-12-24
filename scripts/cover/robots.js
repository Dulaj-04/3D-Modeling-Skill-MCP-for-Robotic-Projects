// The five robots on the cover, drawn from plain shapes. They are illustrations, not designs to print, and copy nobody's robot.
// Units are centimetres, y is up. render.mjs bundles this file and takes the picture.
import * as THREE from "three";
import { RoundedBoxGeometry } from "three/examples/jsm/geometries/RoundedBoxGeometry.js";
import { RoomEnvironment } from "three/examples/jsm/environments/RoomEnvironment.js";

const V = (x, y, z) => new THREE.Vector3(x, y, z);
const mat = (color, roughness = 0.55, metalness = 0) => new THREE.MeshStandardMaterial({ color, roughness, metalness });
const M = {
  orange: mat("#ee5a1c"), blue: mat("#2a7fd4"), green: mat("#77a92e"), pale: mat("#dfe5ea"), yellow: mat("#f2b632"),
  dark: mat("#2a323b", 0.6), rubber: mat("#1d2227", 0.9), metal: mat("#b9c2cb", 0.3, 0.85), glass: mat("#0e1216", 0.12, 0.2),
  board: mat("#1f7a5c", 0.6),
};
const line = new THREE.LineBasicMaterial({ color: "#0c1218", transparent: true, opacity: 0.32 });

function mesh(geometry, material, edges = true) {
  const m = new THREE.Mesh(geometry, material);
  m.castShadow = m.receiveShadow = true;
  if (edges) m.add(new THREE.LineSegments(new THREE.EdgesGeometry(geometry, 32), line));
  return m;
}
const at = (o, x = 0, y = 0, z = 0, rx = 0, ry = 0, rz = 0) => { o.position.set(x, y, z); o.rotation.set(rx, ry, rz); return o; };
const group = (...parts) => { const g = new THREE.Group(); g.add(...parts); return g; };
const box = (w, h, d, material, r = 0.18) => mesh(new RoundedBoxGeometry(w, h, d, 3, Math.min(r, w / 2.01, h / 2.01, d / 2.01)), material, false);

/** Cylinder along an axis, with a small bevel so its rim catches light. */
function cyl(r, h, material, axis = "y", r2 = r) {
  const b = Math.min(0.1, h / 5, r / 5);
  const pts = [[0, -h / 2], [r - b, -h / 2], [r, -h / 2 + b], [r2, h / 2 - b], [r2 - b, h / 2], [0, h / 2]];
  const m = mesh(new THREE.LatheGeometry(pts.map(([x, y]) => new THREE.Vector2(x, y)), 48), material, false);
  if (axis === "x") m.rotation.z = Math.PI / 2;
  if (axis === "z") m.rotation.x = Math.PI / 2;
  return group(m);
}
function hole(shape, x, y, r) { const p = new THREE.Path(); p.absarc(x, y, r, 0, Math.PI * 2, true); shape.holes.push(p); }
function extrude(shape, t, material) {
  const g = new THREE.ExtrudeGeometry(shape, { depth: t - 0.12, bevelThickness: 0.06, bevelSize: 0.06, bevelSegments: 2, curveSegments: 28 });
  g.translate(0, 0, -(t - 0.12) / 2);
  return mesh(g, material);
}
/** Flat link in the xy plane from (0,0) up to (0,len): round ends, narrow middle, a window, a hole at each joint. */
function link(len, r1, r2, t, material, { waist = 0.7, window = true, bore = 0.35 } = {}) {
  const s = new THREE.Shape(), w = Math.min(r1, r2) * waist;
  s.moveTo(r1, 0);
  s.bezierCurveTo(r1, len * 0.22, w, len * 0.2, w, len * 0.5);
  s.bezierCurveTo(w, len * 0.8, r2, len * 0.78, r2, len);
  s.absarc(0, len, r2, 0, Math.PI, false);
  s.bezierCurveTo(-r2, len * 0.78, -w, len * 0.8, -w, len * 0.5);
  s.bezierCurveTo(-w, len * 0.2, -r1, len * 0.22, -r1, 0);
  s.absarc(0, 0, r1, Math.PI, Math.PI * 2, false);
  hole(s, 0, 0, bore); hole(s, 0, len, bore);
  if (window) {
    const p = new THREE.Path(), a = w * 0.5, y1 = r1 + 0.45 + a, y2 = len - r2 - 0.45 - a;
    if (y2 > y1) { p.moveTo(-a, y1); p.absarc(0, y1, a, Math.PI, 0, false); p.lineTo(a, y2); p.absarc(0, y2, a, 0, Math.PI, false); p.closePath(); s.holes.push(p); }
  }
  return extrude(s, t, material);
}
/** Flat deck lying in xz, with cut corners and a grid of holes. */
function deck(l, w, t, material, grid = true) {
  const s = new THREE.Shape(), c = 0.9, a = l / 2, b = w / 2;
  s.moveTo(-a + c, -b); s.lineTo(a - c, -b); s.lineTo(a, -b + c); s.lineTo(a, b - c); s.lineTo(a - c, b); s.lineTo(-a + c, b); s.lineTo(-a, b - c); s.lineTo(-a, -b + c); s.closePath();
  if (grid) for (let x = -a + 1; x <= a - 0.9; x += 1.15) for (const z of [-b + 0.75, b - 0.75]) if (Math.abs(x) < a - c) hole(s, x, z, 0.2);
  const m = extrude(s, t, material); m.rotation.x = -Math.PI / 2; return group(m);
}
/** Screw head seen from the +z side. */
const screw = (x, y, z, r = 0.22) => at(cyl(r, 0.18, M.metal, "z"), x, y, z);
const bolts = (n, R, z, r = 0.17) => group(...Array.from({ length: n }, (_, i) => screw(R * Math.cos((i / n) * 2 * Math.PI), R * Math.sin((i / n) * 2 * Math.PI), z, r)));
/** A joint: motor on one side, bearing on the other, turning about z. */
const joint = (r, w, material = M.dark) => group(cyl(r, w, material, "z"), at(cyl(r * 0.42, w + 0.3, M.metal, "z")), bolts(6, r * 0.72, w / 2 + 0.02, r * 0.1));

function arm() {
  const g = new THREE.Group();
  g.add(at(cyl(4.4, 1.1, M.dark), 0, 0.55, 0), at(cyl(3.7, 2.1, M.pale, "y", 3.2), 0, 2.1, 0), at(cyl(3.35, 0.35, M.metal), 0, 3.3, 0), at(cyl(3.1, 0.8, M.orange), 0, 3.85, 0));
  for (let i = 0; i < 8; i++) g.add(at(cyl(0.24, 0.2, M.metal), 4.05 * Math.cos(i * Math.PI / 4), 1.15, 4.05 * Math.sin(i * Math.PI / 4)));
  const sh = 7.1;
  for (const z of [-1.75, 1.75]) g.add(at(link(sh - 4, 1.9, 1.75, 0.5, M.orange, { waist: 0.95, window: false }), 0, 4, z));
  const upper = at(group(joint(1.35, 3.0)), 0, sh, 0, 0, 0, 0.42);
  for (const z of [-1.15, 1.15]) upper.add(at(link(9.6, 1.6, 1.4, 0.45, M.blue), 0, 0, z));
  for (const y of [3.2, 6.6]) upper.add(at(cyl(0.3, 2.2, M.metal, "z"), 0.75, y, 0), at(cyl(0.3, 2.2, M.metal, "z"), -0.75, y, 0));
  const fore = at(group(joint(1.25, 3.5)), 0, 9.6, 0, 0, 0, -1.75);
  for (const z of [-1.6, 1.6]) fore.add(at(link(3.6, 1.45, 1.3, 0.42, M.orange, { waist: 0.95, window: false }), 0, 0, z));
  fore.add(at(box(2.5, 1.5, 3.3, M.orange, 0.3), 0, 3.9, 0), at(cyl(1.3, 0.7, M.metal), 0, 4.9, 0), at(cyl(1.15, 3.0, M.blue, "y", 0.95), 0, 6.6, 0));
  const wrist = at(group(joint(0.95, 2.5)), 0, 8.8, 0, 0, 0, -1.0);
  for (const z of [-1.05, 1.05]) wrist.add(at(link(2, 1.05, 0.95, 0.35, M.orange, { waist: 1, window: false }), 0, 0, z));
  wrist.add(at(box(4.6, 1.3, 2.4, M.dark, 0.25), 0, 2.7, 0), at(box(4.9, 0.3, 1.3, M.metal, 0.1), 0, 3.4, 0));
  for (const s of [-1, 1]) wrist.add(at(box(0.75, 3.4, 1.9, M.green, 0.2), s * 1.65, 5.1, 0), at(box(0.3, 1.9, 1.7, M.rubber, 0.1), s * 1.18, 5.7, 0), screw(s * 1.65, 4.1, 1.0));
  fore.add(wrist); upper.add(fore); g.add(upper);
  return g;
}

function walker() {
  const g = new THREE.Group(), y = 6.3;
  g.add(at(box(11.5, 2.5, 4.6, M.pale, 0.6), 0, y, 0), at(deck(8.6, 4.2, 0.3, M.blue), -0.4, y + 1.45, 0), at(box(3.4, 0.5, 2.6, M.board, 0.08), -1.4, y + 1.9, 0), at(box(1.0, 0.45, 1.0, M.glass, 0.05), -1.6, y + 2.3, 0));
  g.add(at(box(1.9, 2.3, 3.7, M.dark, 0.5), 6.3, y + 0.15, 0));
  for (const z of [-0.85, 0.85]) g.add(at(cyl(0.62, 0.4, M.metal, "x"), 7.25, y + 0.3, z), at(cyl(0.45, 0.44, M.glass, "x"), 7.3, y + 0.3, z));
  for (const x of [-3, 0, 3]) g.add(screw(x, y + 0.5, 2.3, 0.18), screw(x, y - 0.6, 2.3, 0.18));
  const pose = { "-1-1": [-0.75, 1.42], "-11": [-0.45, 1.3], "1-1": [-0.35, 1.2], "11": [-0.8, 1.5] };
  for (const sx of [-1, 1]) for (const sz of [-1, 1]) {
    const [a, b] = pose[`${sx}${sz}`];
    const hip = at(group(joint(1.45, 1.5)), sx * 4.3, y - 0.3, sz * 3.2);
    const thigh = at(group(at(link(4.7, 1.35, 1.0, 0.7, M.blue, { waist: 0.8 }), 0, 0, 0)), 0, 0, sz * 1.05, 0, 0, Math.PI + a);
    const shin = at(group(joint(0.8, 1.1), at(link(4.6, 0.85, 0.5, 0.5, M.orange, { window: false, waist: 0.9, bore: 0.2 }), 0, 0, 0), at(mesh(new THREE.SphereGeometry(0.78, 32, 20), M.rubber, false), 0, 4.7, 0)), 0, 4.7, 0, 0, 0, b);
    thigh.add(shin); hip.add(thigh); g.add(hip);
  }
  return g;
}

function hand() {
  const g = new THREE.Group();
  g.add(at(cyl(2.9, 0.9, M.dark), 0, 0.45, 0), at(cyl(1.75, 2.6, M.pale, "y", 1.5), 0, 2.1, 0), at(cyl(1.95, 0.5, M.metal), 0, 3.5, 0));
  g.add(at(box(6.0, 5.6, 1.9, M.pale, 0.6), 0, 6.4, 0), at(box(4.4, 3.2, 0.35, M.green, 0.16), 0, 6.3, 0.95));
  for (const [x, y] of [[-1.75, 5.1], [1.75, 5.1], [-1.75, 7.5], [1.75, 7.5]]) g.add(screw(x, y, 1.16, 0.2));
  const finger = (lens, bend, w = 1.15) => {
    const root = new THREE.Group(); let cur = root;
    lens.forEach((l, i) => {
      const seg = at(group(cyl(w * 0.46, w + 0.25, M.metal, "x"), at(box(w, l - 0.35, w * 0.95, i === lens.length - 1 ? M.orange : M.green, 0.3), 0, l / 2, 0)), 0, 0, 0, bend[i]);
      if (i === lens.length - 1) seg.add(at(box(w * 0.82, l * 0.55, 0.2, M.rubber, 0.09), 0, l * 0.55, w * 0.45));
      if (i) seg.position.y = lens[i - 1];
      cur.add(seg); cur = seg;
    });
    return root;
  };
  [[-2.25, 2.0, 1.7, 1.4, 0.1], [-0.75, 2.3, 1.9, 1.5, 0.03], [0.75, 2.2, 1.8, 1.45, -0.04], [2.25, 1.8, 1.4, 1.25, -0.12]].forEach(([x, a, b, c, fan], i) =>
    g.add(at(finger([a, b, c], [0.12 + i * 0.03, 0.22 + i * 0.05, 0.25]), x, 9.45, 0, 0, 0, fan)));
  g.add(at(finger([2.0, 1.8], [0.25, 0.3], 1.25), -3.0, 5.6, 0.3, 0, 0.5, 0.85));
  return g;
}

function rover() {
  const g = new THREE.Group(), R = 2.15;
  g.add(at(deck(12.5, 7, 0.4, M.orange), 0, 2.7, 0), at(deck(10.6, 6.4, 0.35, M.pale), -0.4, 5.3, 0));
  for (const x of [-4.6, 3.8]) for (const z of [-2.4, 2.4]) g.add(at(cyl(0.32, 2.5, M.metal), x, 4, z));
  g.add(at(box(5.6, 1.7, 3.6, M.dark, 0.25), -0.6, 3.85, 0), at(box(5.7, 1.72, 0.9, M.yellow, 0.1), -0.6, 3.85, 0), at(box(3.6, 0.3, 2.7, M.board, 0.05), -2.7, 5.75, 0.3), at(box(1.1, 0.4, 1.1, M.glass, 0.05), -2.7, 6.0, 0.3));
  g.add(at(cyl(1.5, 0.7, M.dark), 2.4, 5.85, 0), at(cyl(1.35, 1.1, M.glass), 2.4, 6.7, 0), at(cyl(1.42, 0.3, M.dark), 2.4, 7.35, 0));
  g.add(at(box(0.4, 1.9, 4.6, M.blue, 0.12), 6.3, 3.9, 0));
  for (const z of [-1.15, 1.15]) g.add(at(cyl(0.82, 0.9, M.metal, "x"), 6.8, 3.95, z), at(cyl(0.62, 0.94, M.dark, "x"), 6.84, 3.95, z));
  for (const x of [-3.9, 3.9]) for (const s of [-1, 1]) {
    const w = group(cyl(R - 0.12, 1.9, M.rubber, "z"), at(cyl(1.4, 1.98, M.blue, "z")), at(cyl(0.5, 2.3, M.metal, "z")), at(bolts(5, 0.95, 1.0, 0.16), 0, 0, 0, s < 0 ? Math.PI : 0));
    for (let i = 0; i < 18; i++) { const a = (i / 18) * 2 * Math.PI; w.add(at(box(0.42, 0.36, 1.9, M.rubber, 0.08), R * Math.cos(a), R * Math.sin(a), 0, 0, 0, a + Math.PI / 2)); }
    g.add(at(w, x, R + 0.12, s * 4.7), at(cyl(0.75, 1.6, M.yellow, "z"), x, R + 0.12, s * 2.9));
  }
  return g;
}

function drone() {
  const g = new THREE.Group();
  g.add(at(deck(5.6, 3.2, 0.3, M.dark, false), 0, 0, 0), at(deck(5.2, 2.9, 0.25, M.blue, false), 0, 1.7, 0), at(box(3.6, 1.1, 2.0, M.yellow, 0.2), -0.2, 2.45, 0), at(box(0.7, 1.2, 2.1, M.rubber, 0.1), -0.2, 2.47, 0), at(box(3.0, 0.9, 2.0, M.board, 0.1), 0, 0.8, 0));
  g.add(at(box(1.1, 1.3, 1.5, M.dark, 0.2), 3.0, 0.75, 0), at(cyl(0.48, 0.5, M.metal, "x"), 3.6, 0.8, 0), at(cyl(0.35, 0.55, M.glass, "x"), 3.63, 0.8, 0));
  const disc = new THREE.MeshBasicMaterial({ color: "#cfe3f5", transparent: true, opacity: 0.16, side: THREE.DoubleSide, depthWrite: false });
  for (const [i, a] of [0.72, Math.PI - 0.72, Math.PI + 0.72, -0.72].entries()) {
    const l = at(link(7.4, 1.0, 1.05, 0.5, M.orange, { waist: 0.62 }), 0, 0, 0, -Math.PI / 2, 0, 0);
    const end = group(at(cyl(0.95, 1.1, M.dark), 0, 0.85, 0), at(cyl(0.98, 0.25, M.metal), 0, 1.35, 0), at(cyl(0.3, 0.7, M.metal), 0, 1.7, 0), at(cyl(0.42, 1.5, M.rubber, "y", 0.5), 0, -0.9, 0));
    const blade = (s) => { const p = new THREE.Shape(); p.moveTo(0, -0.25); p.bezierCurveTo(1, -0.75, 2.6, -0.55, 3.5, -0.12); p.quadraticCurveTo(3.65, 0.1, 3.4, 0.2); p.bezierCurveTo(2.4, 0.35, 1, 0.3, 0, 0.25); const m = mesh(new THREE.ExtrudeGeometry(p, { depth: 0.1, bevelEnabled: false }), M.pale, false); return at(group(at(m, 0, 0, 0, -Math.PI / 2 + 0.15)), 0, 1.85, 0, 0, s, 0); };
    end.add(blade(0.5 + i), blade(0.5 + i + Math.PI));
    const d = new THREE.Mesh(new THREE.CircleGeometry(3.6, 64), disc); end.add(at(d, 0, 1.88, 0, -Math.PI / 2));
    const holder = at(group(l, at(end, 0, 0, -7.4)), 0, 0.25, 0, 0, a - Math.PI / 2, 0);
    g.add(holder);
  }
  return g;
}

window.draw = (width, height, scale) => {
  const renderer = new THREE.WebGLRenderer({ antialias: true, alpha: true, preserveDrawingBuffer: true });
  renderer.setPixelRatio(scale); renderer.setSize(width, height); renderer.setClearColor(0, 0);
  renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap;
  renderer.toneMapping = THREE.ACESFilmicToneMapping; renderer.toneMappingExposure = 0.92;
  document.body.append(renderer.domElement);
  const scene = new THREE.Scene();
  scene.environment = new THREE.PMREMGenerator(renderer).fromScene(new RoomEnvironment(), 0.04).texture;
  scene.environmentIntensity = 0.42;
  const sun = new THREE.DirectionalLight("#fff4e6", 2.3);
  sun.position.set(-18, 46, 34); sun.castShadow = true; sun.shadow.mapSize.set(4096, 4096); sun.shadow.radius = 5; sun.shadow.bias = -0.0004; sun.shadow.normalBias = 0.03;
  Object.assign(sun.shadow.camera, { left: -45, right: 45, top: 45, bottom: -45, near: 1, far: 140 });
  const rim = new THREE.DirectionalLight("#9cc8ff", 1.1); rim.position.set(30, 18, -30);
  scene.add(sun, rim);
  const floor = new THREE.Mesh(new THREE.PlaneGeometry(300, 300), new THREE.ShadowMaterial({ opacity: 0.38 }));
  floor.rotation.x = -Math.PI / 2; floor.receiveShadow = true; scene.add(floor);
  const put = (o, x, y, z, turn, size) => { at(o, x, y, z, 0, turn, 0); o.scale.setScalar(size); scene.add(o); };
  put(arm(), -5.5, 0, -9, -0.1, 1.18);
  put(drone(), 17, 20.6, -8, -0.55, 0.88);
  put(hand(), 18, 0, -6, -0.25, 1.08);
  put(walker(), -7.6, 0, 9, -0.55, 0.98);
  put(rover(), 12, 0, 11, -0.62, 1.0);
  const cam = new THREE.PerspectiveCamera(21.6, width / height, 1, 400);
  cam.position.set(6, 34, 92); cam.lookAt(V(2.6, 9.3, 0));
  renderer.render(scene, cam);
};
