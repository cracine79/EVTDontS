// Graph builder engine for graph FRQ parts: students label, shift curves, mark points and shade areas on a
// numbered supply-and-demand grid. Everything they do is kept as plain data (the "state"), and each graph
// part is scored by rules against that data (gradeGraphPart), so no AI is needed for graph parts.
//
// The setup comes from the FRQ (frq.graph):
// {
//   "x": {"max": 100, "step": 10}, "y": {"max": 12, "step": 1},
//   "curves": [{"id": "D", "a": 10, "b": -0.1}, {"id": "S", "a": 4, "b": 0.05}],   // P = a + b·Q
//   "labels": {"axisX": [...], "axisY": [...], "curve": [...], "price": ["P_E", ...], "qty": ["Q_E", ...]},
//   "labelHelp": {"P_E": "equilibrium price", ...},
//   "shades": [{"id": "rev", "name": "Tax revenue", "color": "--u4"}, ...],
//   "derived": {                          // points read off the STUDENT's graph, for consistency scoring
//     "E0": {"cross": ["D", "S"]},
//     "T":  {"shiftOf": "S", "dir": "up", "label": "Supply + Tax"},   // the student's shifted curve
//     "E1": {"cross": ["D", "T"]},
//     "PP": {"on": "S", "atQ": "E1"},
//     "QS": {"on": "S", "atP": 5}       // a point on a curve at a given price (price ceilings and floors)
//   },
//   "noShift": true,                    // hide "Shift a curve" when no part needs it
//   "example": { ...a state that earns every point }
// }
// Labels like "P_consumer" are drawn as P with a subscript.
//
// A graph part's check (frq_part.check), one of:
//   {"type": "labels", "axes": {"x": "Quantity", "y": "Price"}, "curves": {"D": "Demand", "S": "Supply"},
//    "point": "E0", "price": "P_E", "qty": "Q_E"}
//   {"type": "shift", "curve": "T", "by": 3, "label": "Supply + Tax", "msgs": {...}}   // no "by": any amount
//   (labels: "where" names a point that isn't an equilibrium, e.g. "on D_1 at the $6 price")
//   {"type": "point", "point": "E1", "price": "P_consumer", "qty": "Q_T", "where": "..."}
//   {"type": "shade", "shade": "rev", "polygon": [["0", "PP.p"], ["E1.q", "PP.p"], ...], "where": "..."}

const W = 650, H = 540, X0 = 140, X1 = 500, Y0 = 460, Y1 = 60

const r2 = (n) => Math.round(n * 100) / 100
const key = (n) => r2(n).toFixed(2)
const near = (a, b) => Math.abs(a - b) < 0.011
export const fmt = (n) => Number.isInteger(r2(n)) ? String(r2(n)) : r2(n).toFixed(2)
const esc = (s) => String(s).replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]))
const SUB = /^([A-Z])_(.+)$/
export const labelHtml = (t) => { const m = SUB.exec(t || ''); return m ? `${m[1]}<sub>${esc(m[2])}</sub>` : esc(t || '') }
export const labelText = (t) => (t || '').replace('_', '')

export function freshState(setup) {
    return {
        axes: { x: null, y: null },
        curves: setup.curves.map((c) => ({ id: c.id, base: c.id, a: c.a, b: c.b, label: null })),
        points: [], priceLabels: {}, qtyLabels: {}, shades: [], nextId: 1,
    }
}

// ---------- geometry (in graph units) ----------
function makeGeom(setup) {
    const QMAX = setup.x.max, PMAX = setup.y.max
    const qx = (q) => X0 + (q / QMAX) * (X1 - X0)
    const py = (p) => Y0 - (p / PMAX) * (Y0 - Y1)
    const xq = (x) => (x - X0) / (X1 - X0) * QMAX
    const yp = (y) => (Y0 - y) / (Y0 - Y1) * PMAX
    const pAt = (c, q) => c.a + c.b * q
    const segment = (c) => {
        let lo = 0, hi = QMAX
        if (c.b !== 0) {
            const q0 = -c.a / c.b, q1 = (PMAX - c.a) / c.b
            lo = Math.max(0, Math.min(q0, q1)); hi = Math.min(QMAX, Math.max(q0, q1))
        } else if (c.a < 0 || c.a > PMAX) return null
        if (hi - lo < QMAX / 200) return null
        return [lo, hi]
    }
    const intersect = (c1, c2) => {
        if (!c1 || !c2 || near(c1.b, c2.b)) return null
        const q = (c2.a - c1.a) / (c1.b - c2.b), p = pAt(c1, q)
        if (q < -0.01 || q > QMAX + 0.01 || p < -0.01 || p > PMAX + 0.01) return null
        return { q: r2(q), p: r2(p) }
    }
    const distToCurve = (c, x, y) => {
        const s = segment(c); if (!s) return Infinity
        const ax = qx(s[0]), ay = py(pAt(c, s[0])), bx = qx(s[1]), by = py(pAt(c, s[1]))
        const dx = bx - ax, dy = by - ay
        let t = ((x - ax) * dx + (y - ay) * dy) / (dx * dx + dy * dy); t = Math.max(0, Math.min(1, t))
        return Math.hypot(x - (ax + t * dx), y - (ay + t * dy))
    }
    return { QMAX, PMAX, qx, py, xq, yp, pAt, segment, intersect, distToCurve }
}

// The student's curves and points that the checks refer to (E0, T, E1, PP, ...)
export function derive(setup, st) {
    const g = makeGeom(setup)
    const out = {}
    const curve = (id) => out[id]?.curve || st.curves.find((c) => c.base === id)
    for (const [name, d] of Object.entries(setup.derived || {})) {
        if (d.shiftOf) {
            const base = st.curves.find((c) => c.base === d.shiftOf)
            const copies = st.curves.filter((c) => c.of === d.shiftOf && (d.dir === 'down' ? c.a < base.a : c.a > base.a))
            const c = copies.find((x) => x.label === d.label) || copies[0]
            out[name] = c ? { curve: c, shift: r2(c.a - base.a) } : null
        } else if (d.cross) {
            const [a, b] = d.cross.map(curve)
            out[name] = (a && b) ? g.intersect(a, b) : null
        } else if (d.on && d.atP != null) {
            const c = curve(d.on)
            out[name] = c && c.b !== 0 ? { q: r2((d.atP - c.a) / c.b), p: d.atP } : null
        } else if (d.on) {
            const at = out[d.atQ], c = curve(d.on)
            out[name] = at && c ? { q: at.q, p: r2(g.pAt(c, at.q)) } : null
        }
    }
    return out
}

// Shading masks: flood fill bounded by the axes, the original curves and the dashed guides.
// Shifted curves are not edges: students shade straight across them on paper.
function makeRaster(setup) {
    const g = makeGeom(setup)
    const off = document.createElement('canvas'); off.width = W; off.height = H
    const ctx = off.getContext('2d', { willReadFrequently: true })
    const barrier = (st) => {
        ctx.clearRect(0, 0, W, H)
        ctx.strokeStyle = '#000'; ctx.lineWidth = 3; ctx.lineCap = 'round'
        ctx.strokeRect(X0, Y1, X1 - X0, Y0 - Y1)
        for (const c of st.curves) {
            if (!c.base) continue
            const s = g.segment(c); if (!s) continue
            ctx.beginPath(); ctx.moveTo(g.qx(s[0]), g.py(g.pAt(c, s[0]))); ctx.lineTo(g.qx(s[1]), g.py(g.pAt(c, s[1]))); ctx.stroke()
        }
        for (const pt of st.points) {
            ctx.beginPath(); ctx.moveTo(X0, g.py(pt.p)); ctx.lineTo(g.qx(pt.q), g.py(pt.p)); ctx.lineTo(g.qx(pt.q), Y0); ctx.stroke()
        }
        const d = ctx.getImageData(0, 0, W, H).data, b = new Uint8Array(W * H)
        for (let i = 0; i < W * H; i++) b[i] = d[i * 4 + 3] > 30 ? 1 : 0
        return b
    }
    const flood = (b, sx, sy) => {
        sx = Math.round(sx); sy = Math.round(sy)
        const inside = (x, y) => x > X0 && x < X1 && y > Y1 && y < Y0
        if (!inside(sx, sy)) return null
        if (b[sy * W + sx]) {
            let found = false
            for (let r = 1; r <= 6 && !found; r++) for (const [dx, dy] of [[r, 0], [-r, 0], [0, r], [0, -r]]) {
                if (inside(sx + dx, sy + dy) && !b[(sy + dy) * W + sx + dx]) { sx += dx; sy += dy; found = true; break }
            }
            if (!found) return null
        }
        const m = new Uint8Array(W * H), stack = new Int32Array(W * H)
        let n = 0; stack[n++] = sy * W + sx; m[sy * W + sx] = 1
        while (n) {
            const i = stack[--n], x = i % W, y = (i / W) | 0
            const nb = [x > 0 ? i - 1 : -1, x < W - 1 ? i + 1 : -1, y > 0 ? i - W : -1, y < H - 1 ? i + W : -1]
            for (const j of nb) if (j >= 0 && !m[j] && !b[j]) { m[j] = 1; stack[n++] = j }
        }
        return m
    }
    const cells = (st, b) => st.shades.map((s) => ({ ...s, mask: flood(b, g.qx(s.q), g.py(s.p)) })).filter((s) => s.mask)
    const polygon = (poly, b) => {
        ctx.clearRect(0, 0, W, H); ctx.fillStyle = '#000'
        ctx.beginPath(); poly.forEach(([q, p], i) => i ? ctx.lineTo(g.qx(q), g.py(p)) : ctx.moveTo(g.qx(q), g.py(p))); ctx.closePath(); ctx.fill()
        const d = ctx.getImageData(0, 0, W, H).data, m = new Uint8Array(W * H)
        for (let i = 0; i < W * H; i++) m[i] = d[i * 4 + 3] > 127 && !b[i] ? 1 : 0
        return m
    }
    return { barrier, flood, cells, polygon }
}
function overlap(a, t) {
    let inter = 0, uni = 0, tn = 0, an = 0
    for (let i = 0; i < a.length; i++) { if (a[i] && t[i]) inter++; if (a[i] || t[i]) uni++; if (t[i]) tn++; if (a[i]) an++ }
    return { iou: uni ? inter / uni : 0, covered: tn ? inter / tn : 0, area: an }
}

// ---------- scoring ----------
const has = (st, pt) => st.points.some((x) => near(x.q, pt.q) && near(x.p, pt.p))
const subHtml = (t) => labelHtml(t)

// Returns {earned, feedback} for one graph part. Feedback is HTML (labels with subscripts).
export function gradeGraphPart(setup, st, check) {
    const d = derive(setup, st)
    const needs = (name) => {
        if (d[name]) return null
        // name the shifted curve the student still has to draw, when that's what's missing
        const missing = Object.entries(setup.derived || {}).find(([n, spec]) => spec.shiftOf && !d[n])
        if (missing) return `Draw ${subHtml(missing[1].label)} first. This part is scored from the curve you draw.`
        return 'Finish the earlier parts of the graph first. This part is scored from your own graph.'
    }
    if (check.type === 'labels') {
        const miss = []
        if (check.axes?.y && st.axes.y !== check.axes.y) miss.push(`label the vertical axis ${esc(check.axes.y)}`)
        if (check.axes?.x && st.axes.x !== check.axes.x) miss.push(`label the horizontal axis ${esc(check.axes.x)}`)
        for (const [id, want] of Object.entries(check.curves || {})) {
            const c = st.curves.find((x) => x.base === id)
            const other = Object.entries(check.curves).find(([oid, w]) => oid !== id && w === c?.label)
            const slope = setup.curves.find((x) => x.id === id).b < 0 ? 'downward-sloping' : 'upward-sloping'
            if (c?.label !== want) miss.push(other ? `the ${slope} curve is ${subHtml(want)}, not ${subHtml(c.label)}` : `label the ${slope} curve ${subHtml(want)}`)
        }
        if (check.point) {
            const pt = d[check.point]
            const what = check.where ? 'that' : 'the equilibrium'
            if (!pt || !has(st, pt)) miss.push(check.where ? `mark the point ${esc(check.where)}` : 'mark the point where the curves cross')
            else {
                if (check.price && st.priceLabels[key(pt.p)] !== check.price) miss.push(`label ${what} price ${subHtml(check.price)}`)
                if (check.qty && st.qtyLabels[key(pt.q)] !== check.qty) miss.push(`label ${what} quantity ${subHtml(check.qty)}`)
            }
        }
        return { earned: !miss.length, feedback: miss.length ? `To earn this point: ${miss.join('; ')}.` : `Axes, curves, and ${check.where ? 'the point' : 'equilibrium'} are all labeled correctly.` }
    }
    if (check.type === 'shift') {
        const spec = setup.derived[check.curve], base = spec.shiftOf
        const baseCurve = st.curves.find((c) => c.base === base)
        const baseName = subHtml(check.baseName || base)
        const copies = st.curves.filter((c) => c.of === base)
        const t = d[check.curve]
        const msgs = check.msgs || {}
        if (!copies.length) {
            const wrongCurve = st.curves.some((c) => c.of && c.of !== base)
            return { earned: false, feedback: wrongCurve ? (msgs.wrongCurve || `You shifted the wrong curve. Shift ${baseName}.`) : `Use "Shift a curve" and drag ${baseName} to draw the new curve.` }
        }
        if (!t) return { earned: false, feedback: msgs.wrongDir || `You shifted ${baseName} the wrong way.` }
        if (check.by != null && !near(Math.abs(t.shift), check.by)) {
            const amt = (n) => `${setup.y.prefix ?? '$'}${fmt(n)}`
            return { earned: false, feedback: `Your new curve is ${amt(Math.abs(t.shift))} ${spec.dir === 'down' ? 'below' : 'above'} ${esc(baseName)}. It should be exactly ${amt(check.by)} ${spec.dir === 'down' ? 'below' : 'above'} at every quantity. Later parts are still scored from your curve.` }
        }
        if (check.label && t.curve.label !== check.label) return { earned: false, feedback: `The shift is right. Label the new curve ${subHtml(check.label)}.` }
        void baseCurve
        return { earned: true, feedback: msgs.ok || `${check.by != null ? 'Shifted by exactly the right amount' : 'Shifted the right way'} and labeled ${subHtml(check.label)}.` }
    }
    if (check.type === 'point') {
        const n = needs(check.point); if (n) return { earned: false, feedback: n }
        const pt = d[check.point]
        if (!has(st, pt)) return { earned: false, feedback: `Mark the point ${esc(check.where || '')}.`.replace(' .', '.') }
        const gotP = st.priceLabels[key(pt.p)], gotQ = st.qtyLabels[key(pt.q)]
        if (check.price && gotP !== check.price) {
            return { earned: false, feedback: gotP ? `That price is ${subHtml(check.price)}, not ${subHtml(gotP)}. ${esc(check.priceHint || '')}`.trim() : `Label that price ${subHtml(check.price)}.` }
        }
        if (check.qty && gotQ !== check.qty) return { earned: false, feedback: `Label that quantity ${subHtml(check.qty)}.` }
        const parts = []
        if (check.price) parts.push(`${subHtml(check.price)} = $${fmt(pt.p)}`)
        if (check.qty) parts.push(`${subHtml(check.qty)} = ${fmt(pt.q)}`)
        if (!parts.length) return { earned: true, feedback: esc(check.ok || `Marked at a quantity of ${fmt(pt.q)} and a price of $${fmt(pt.p)}.`) }
        return { earned: true, feedback: `${parts.join(' and ')}, read from your graph.` }
    }
    if (check.type === 'shade') {
        const refs = new Set(check.polygon.flat().filter((v) => typeof v === 'string' && v.includes('.')).map((v) => v.split('.')[0]))
        for (const r of refs) { const n = needs(r); if (n) return { earned: false, feedback: n } }
        const val = (v) => typeof v === 'number' ? v : v.includes('.') ? d[v.split('.')[0]][v.split('.')[1]] : Number(v)
        const poly = check.polygon.map(([q, p]) => [val(q), val(p)])
        const R = makeRaster(setup), b = R.barrier(st), cells = R.cells(st, b)
        const union = (id) => { const m = new Uint8Array(W * H); for (const c of cells) if (c.cat === id) for (let i = 0; i < m.length; i++) if (c.mask[i]) m[i] = 1; return m }
        const mine = union(check.shade), r = overlap(mine, R.polygon(poly, b))
        const where = esc(check.where || 'the area')
        if (r.iou >= 0.8) return { earned: true, feedback: `Correct: ${where}.` }
        const name = (setup.shades.find((s) => s.id === check.shade)?.name || 'that area').toLowerCase()
        if (!r.area) return { earned: false, feedback: `Nothing is shaded as ${esc(name)} yet. It's ${where}.` }
        if (r.covered > 0.9) return { earned: false, feedback: `Your shading goes past the edges. Mark the points first so the dashed lines box it in. It's ${where}.` }
        if (r.covered > 0.3) return { earned: false, feedback: `Part of the area is missing. It's ${where}. A dashed line may split it, so tap each piece.` }
        return { earned: false, feedback: `That isn't the right area. It's ${where}.` }
    }
    return { earned: false, feedback: 'This part could not be scored.' }
}

// Plain-text description of the student's graph, sent with typed parts so the AI grader can award
// consistency points (e.g. "tax revenue = $3 × your Q_T").
export function describeGraph(setup, st) {
    const d = derive(setup, st), lines = []
    const name = (c) => c.label || 'an unlabeled curve'
    for (const c of st.curves.filter((x) => !x.base)) {
        const base = st.curves.find((x) => x.base === c.of)
        const k = r2(c.a - base.a)
        lines.push(`${name(c)}: drawn ${k > 0 ? 'up' : 'down'} $${fmt(Math.abs(k))} from ${name(base)}.`)
    }
    const ref = Object.entries(setup.derived || {}).filter(([n, spec]) => !spec.shiftOf && d[n] && spec.desc)
    if (ref.length) lines.push('Where the curves meet these prices and quantities (computed from the curves, not labels the student placed):')
    for (const [n, spec] of ref) lines.push(`${spec.desc}: quantity ${fmt(d[n].q)}, price $${fmt(d[n].p)}.`)
    if (st.points.length) lines.push('Points the student marked, with the axis labels the student placed at those values:')
    for (const pt of st.points) {
        const lp = st.priceLabels[key(pt.p)], lq = st.qtyLabels[key(pt.q)]
        lines.push(`Marked point at quantity ${fmt(pt.q)}, price $${fmt(pt.p)}${lp || lq ? ` (labeled ${[lp, lq].filter(Boolean).map(labelText).join(', ')})` : ''}.`)
    }
    return lines.join('\n') || 'The student has not drawn anything on the graph.'
}

// ---------- the interactive builder ----------
export function mountBuilder(root, setup, { initial, onChange } = {}) {
    const g = makeGeom(setup)
    const R = makeRaster(setup)
    let state = initial ? JSON.parse(JSON.stringify(initial)) : freshState(setup)
    let history = [], tool = 'mark', drag = null, barrier = null, readOnly = false, menu = null, FS = 17
    const shadeIds = setup.shades.map((s) => s.id)

    root.innerHTML = `
      <div class="gb-toolbar" role="toolbar" aria-label="Graph tools">
        ${setup.noShift ? '' : '<button type="button" class="gb-tool" data-tool="shift">Shift a curve</button>'}
        <button type="button" class="gb-tool" data-tool="mark">Mark a point</button>
        ${setup.shades.map((s) => `<button type="button" class="gb-tool" data-tool="${esc(s.id)}"><span class="gb-swatch" data-swatch="${esc(s.id)}"></span>Shade ${esc(s.short || s.name.toLowerCase())}</button>`).join('')}
      </div>
      <div class="gb-toolbar" role="toolbar" aria-label="Fix mistakes">
        <button type="button" class="gb-tool" data-tool="erase">Erase</button>
        <button type="button" class="gb-btn" data-act="undo">Undo</button>
        <button type="button" class="gb-btn" data-act="reset">Start over</button>
      </div>
      <p class="gb-hint"></p>
      <div class="gb-graph">
        <canvas width="${W}" height="${H}" aria-hidden="true"></canvas>
        <svg viewBox="0 0 ${W} ${H}" role="img" aria-label="Graph you can edit"></svg>
      </div>`
    const svg = root.querySelector('svg'), graphEl = root.querySelector('.gb-graph')
    const sctx = root.querySelector('canvas').getContext('2d')
    const hint = root.querySelector('.gb-hint')

    const css = (n) => getComputedStyle(root).getPropertyValue(n).trim()
    const toRgb = (color) => {
        const c = document.createElement('canvas').getContext('2d'); c.fillStyle = color
        const v = c.fillStyle
        if (v.startsWith('#')) return [1, 3, 5].map((i) => parseInt(v.slice(i, i + 2), 16))
        return (v.match(/\d+/g) || [0, 0, 0]).slice(0, 3).map(Number)
    }
    const emit = () => onChange && onChange(JSON.parse(JSON.stringify(state)))
    const push = () => { history.push(JSON.stringify(state)); if (history.length > 100) history.shift() }

    const sizeText = () => {
        const w = svg.getBoundingClientRect().width || W
        FS = Math.max(17, 12.5 / (w / W))
    }
    const labelMarkup = (t) => {
        const m = SUB.exec(t)
        return m ? `${m[1]}<tspan dy="${FS * 0.3}" font-size="${FS * 0.72}">${esc(m[2])}</tspan>` : esc(t)
    }
    const chipW = (t) => {
        const m = SUB.exec(t)
        const txt = m ? FS * 0.64 + m[2].length * FS * 0.72 * 0.56 : t.length * FS * 0.58
        return Math.max(FS * 1.8, txt + FS * 0.95)
    }
    const chip = (x, y, text, kind, k, ax = 'middle', ay = 'middle') => {
        const w = chipW(text || '?'), h = FS * 1.6
        let rx = ax === 'end' ? x - w : ax === 'start' ? x : x - w / 2
        let ry = ay === 'top' ? y : ay === 'bottom' ? y - h : y - h / 2
        rx = Math.max(2, Math.min(W - 2 - w, rx)); ry = Math.max(2, Math.min(H - 2 - h, ry))
        return `<g class="gb-chip ${text ? 'filled' : 'empty'}" data-kind="${kind}" data-key="${esc(k)}" tabindex="${readOnly ? -1 : 0}" role="button" aria-label="Choose label">
          <rect x="${rx}" y="${ry}" width="${w}" height="${h}" rx="7"/>
          <text x="${rx + w / 2}" y="${ry + h / 2 + FS * 0.33}" text-anchor="middle" font-size="${FS}">${text ? labelMarkup(text) : '?'}</text></g>`
    }

    function render() {
        sizeText()
        barrier = R.barrier(state)
        const ink = css('--ink') || '#1C2326', muted = css('--muted') || '#586469', grid = css('--line') || '#DDE3E0'
        const newc = css('--u5-text') || '#D0590F'
        const TS = Math.max(11, FS * 0.66)
        const xs = setup.x.step, ys = setup.y.step, pre = setup.y.prefix ?? ''
        let s = ''
        for (let q = xs; q <= g.QMAX + 1e-9; q += xs) s += `<line x1="${g.qx(q)}" y1="${Y1}" x2="${g.qx(q)}" y2="${Y0}" stroke="${grid}" stroke-width="1"/>`
        for (let p = ys; p <= g.PMAX + 1e-9; p += ys) s += `<line x1="${X0}" y1="${g.py(p)}" x2="${X1}" y2="${g.py(p)}" stroke="${grid}" stroke-width="1"/>`
        for (let p = 0; p <= g.PMAX + 1e-9; p += ys) s += `<text x="${X0 - 7}" y="${g.py(p) + TS * 0.35}" text-anchor="end" font-size="${TS}" fill="${muted}">${pre}${fmt(p)}</text>`
        for (let q = 0; q <= g.QMAX + 1e-9; q += xs) s += `<text x="${g.qx(q)}" y="${Y0 + TS + 4}" text-anchor="middle" font-size="${TS}" fill="${muted}">${fmt(q)}</text>`
        for (const pt of state.points) s += `<polyline points="${X0},${g.py(pt.p)} ${g.qx(pt.q)},${g.py(pt.p)} ${g.qx(pt.q)},${Y0}" fill="none" stroke="${ink}" stroke-width="1.6" stroke-dasharray="6 5"/>`
        for (const c of state.curves) {
            const sg = g.segment(c); if (!sg) continue
            s += `<line x1="${g.qx(sg[0])}" y1="${g.py(g.pAt(c, sg[0]))}" x2="${g.qx(sg[1])}" y2="${g.py(g.pAt(c, sg[1]))}" stroke="${c.base ? ink : newc}" stroke-width="3" stroke-linecap="round"/>`
        }
        s += `<line x1="${X0}" y1="${Y1 - 10}" x2="${X0}" y2="${Y0}" stroke="${ink}" stroke-width="2.5"/>`
        s += `<line x1="${X0}" y1="${Y0}" x2="${X1 + 8}" y2="${Y0}" stroke="${ink}" stroke-width="2.5"/>`
        for (const pt of state.points) s += `<circle cx="${g.qx(pt.q)}" cy="${g.py(pt.p)}" r="6" fill="${ink}"/>`
        s += chip(X0 - 24, Y1 - 20, state.axes.y, 'axisY', 'y', 'start', 'bottom')
        // below the tick numbers: a long label ("Quantity of labor") is pushed left and would cover them
        s += chip(X1 + 18, Y0 + TS + 12, state.axes.x, 'axisX', 'x', 'start', 'top')
        for (const c of state.curves) {
            const sg = g.segment(c); if (!sg) continue
            const q = sg[0] + 0.84 * (sg[1] - sg[0]), x = g.qx(q) + 10, y = g.py(g.pAt(c, q))
            s += c.b < 0 ? chip(x, y - 10, c.label, 'curve', c.id, 'start', 'bottom') : chip(x, y + 10, c.label, 'curve', c.id, 'start', 'top')
        }
        const ps = new Set(), qs = new Set()
        for (const pt of state.points) {
            const pk = key(pt.p), qk = key(pt.q)
            if (!ps.has(pk)) { ps.add(pk); s += chip(X0 - 7 - TS * 1.8, g.py(pt.p), state.priceLabels[pk], 'price', pk, 'end') }
            if (!qs.has(qk)) { qs.add(qk); s += chip(g.qx(pt.q), Y0 + TS + 12, state.qtyLabels[qk], 'qty', qk, 'middle', 'top') }
        }
        svg.innerHTML = s
        // shading
        const img = sctx.createImageData(W, H)
        const cols = Object.fromEntries(setup.shades.map((sh) => [sh.id, toRgb(css(sh.color) || sh.color)]))
        for (const c of R.cells(state, barrier)) {
            const [r, gg, b] = cols[c.cat] || [128, 128, 128]
            for (let i = 0; i < W * H; i++) if (c.mask[i]) { img.data[i * 4] = r; img.data[i * 4 + 1] = gg; img.data[i * 4 + 2] = b; img.data[i * 4 + 3] = 110 }
        }
        sctx.putImageData(img, 0, 0)
        root.querySelectorAll('[data-swatch]').forEach((el) => { el.style.background = `rgb(${cols[el.dataset.swatch].join(',')})` })
        root.classList.toggle('gb-readonly', readOnly)
    }

    const HINTS = {
        shift: 'Drag a curve to shift it. A new curve appears and the original stays in place. Drag the new curve again to adjust it.',
        mark: 'Tap where two curves cross (or a spot on a curve) to mark it. Dashed lines go to both axes. Then tap the ? boxes to label them.',
        erase: 'Tap a point, a curve you added, or a shaded area to remove it.',
    }
    for (const sh of setup.shades) HINTS[sh.id] = `Tap inside an area to shade it as ${sh.name.toLowerCase()}. Tap a shaded area again to clear it. The dashed lines are the edges.`
    function setTool(t) {
        tool = t
        root.querySelectorAll('.gb-tool').forEach((b) => b.setAttribute('aria-pressed', String(b.dataset.tool === t)))
        svg.classList.toggle('gb-drag', t === 'shift' && !readOnly)
        hint.textContent = readOnly ? '' : HINTS[t]
    }
    root.querySelectorAll('.gb-tool').forEach((b) => b.addEventListener('click', () => setTool(b.dataset.tool)))
    root.querySelector('[data-act="undo"]').addEventListener('click', () => {
        if (readOnly || !history.length) return
        state = JSON.parse(history.pop()); closeMenu(); render(); emit()
    })
    root.querySelector('[data-act="reset"]').addEventListener('click', () => {
        if (readOnly) return
        push(); state = freshState(setup); closeMenu(); render(); emit()
    })

    const toVB = (e) => {
        const r = svg.getBoundingClientRect()
        return { x: (e.clientX - r.left) / r.width * W, y: (e.clientY - r.top) / r.height * H, scale: r.width / W }
    }
    const step = setup.shiftStep || setup.y.step
    svg.addEventListener('pointerdown', (e) => {
        if (readOnly || e.target.closest('.gb-chip') || tool !== 'shift') return
        const v = toVB(e), tol = 22 / v.scale
        let best = null, bd = tol
        for (const c of state.curves) { const dd = g.distToCurve(c, v.x, v.y); if (dd < bd) { bd = dd; best = c } }
        if (!best) return
        e.preventDefault()
        push()
        let target = best
        if (best.base) {
            if (state.curves.filter((c) => !c.base).length >= 4) { history.pop(); return }
            target = { id: 'c' + state.nextId++, of: best.base, a: best.a, b: best.b, label: null }
            state.curves.push(target)
        }
        drag = { id: target.id, a0: target.a, q0: g.xq(v.x), p0: g.yp(v.y), created: !!best.base }
        svg.setPointerCapture(e.pointerId)
    })
    svg.addEventListener('pointermove', (e) => {
        if (!drag) return
        const v = toVB(e), c = state.curves.find((x) => x.id === drag.id)
        const dq = g.xq(v.x) - drag.q0, dp = g.yp(v.y) - drag.p0
        const a = Math.round((drag.a0 + dp - c.b * dq) / step) * step
        const lo = c.b < 0 ? step : -g.PMAX + step, hi = c.b < 0 ? g.PMAX * 2 : g.PMAX - step
        const na = r2(Math.max(lo, Math.min(hi, a)))
        if (na !== c.a) { c.a = na; render() }
    })
    const dropStranded = () => {
        state.points = state.points.filter((pt) => state.curves.some((cv) => Math.abs(g.pAt(cv, pt.q) - pt.p) < 0.02))
        cleanLabels()
    }
    const endDrag = () => {
        if (!drag) return
        const c = state.curves.find((x) => x.id === drag.id)
        const base = state.curves.find((b) => b.base && b.base === c.of)
        if (drag.created && base && near(c.a, base.a)) { state.curves = state.curves.filter((x) => x !== c); history.pop() }
        dropStranded()
        drag = null; render(); emit()
    }
    svg.addEventListener('pointerup', endDrag)
    svg.addEventListener('pointercancel', endDrag)
    function cleanLabels() {
        const ps = new Set(state.points.map((p) => key(p.p))), qs = new Set(state.points.map((p) => key(p.q)))
        for (const k of Object.keys(state.priceLabels)) if (!ps.has(k)) delete state.priceLabels[k]
        for (const k of Object.keys(state.qtyLabels)) if (!qs.has(k)) delete state.qtyLabels[k]
    }

    svg.addEventListener('click', (e) => {
        if (readOnly) return
        const ch = e.target.closest('.gb-chip')
        if (ch) { openMenu(ch); return }
        if (tool === 'shift') return
        const v = toVB(e), tol = 22 / v.scale
        if (tool === 'mark') markAt(v, tol)
        else if (tool === 'erase') eraseAt(v, tol)
        else if (shadeIds.includes(tool)) shadeAt(v, tool)
    })
    function markAt(v, tol) {
        const cands = [], cs = state.curves
        for (let i = 0; i < cs.length; i++) for (let j = i + 1; j < cs.length; j++) { const p = g.intersect(cs[i], cs[j]); if (p) cands.push({ ...p, bonus: 8 }) }
        const qList = new Set(); for (let q = 0; q <= g.QMAX + 1e-9; q += setup.x.step / 2) qList.add(r2(q)); for (const pt of state.points) qList.add(pt.q)
        for (const c of cs) for (const q of qList) { const p = g.pAt(c, q); if (p >= 0 && p <= g.PMAX) cands.push({ q, p: r2(p), bonus: state.points.some((pt) => near(pt.q, q)) ? 4 : 0 }) }
        let best = null, bd = Infinity
        for (const c of cands) { const dd = Math.hypot(g.qx(c.q) - v.x, g.py(c.p) - v.y) - c.bonus; if (dd < bd) { bd = dd; best = c } }
        if (!best || bd > tol) return
        if (state.points.some((p) => near(p.q, best.q) && near(p.p, best.p))) return
        push(); state.points.push({ q: best.q, p: best.p }); render(); emit()
    }
    const sameMask = (a, b) => { for (let i = 0; i < a.length; i += 97) if (a[i] !== b[i]) return false; return true }
    function shadeAt(v, cat) {
        const m = R.flood(barrier, v.x, v.y); if (!m) return
        const hit = R.cells(state, barrier).find((c) => c.mask[Math.round(v.y) * W + Math.round(v.x)] || sameMask(c.mask, m))
        push()
        if (hit) {
            state.shades = state.shades.filter((s) => !(s.q === hit.q && s.p === hit.p))
            if (hit.cat === cat) { render(); emit(); return }
        }
        state.shades.push({ cat, q: r2(g.xq(v.x)), p: r2(g.yp(v.y)) })
        render(); emit()
    }
    function eraseAt(v, tol) {
        const pi = state.points.findIndex((pt) => Math.hypot(g.qx(pt.q) - v.x, g.py(pt.p) - v.y) < tol)
        if (pi >= 0) { push(); state.points.splice(pi, 1); cleanLabels(); render(); emit(); return }
        const c = state.curves.find((x) => !x.base && g.distToCurve(x, v.x, v.y) < tol)
        if (c) { push(); state.curves = state.curves.filter((x) => x !== c); dropStranded(); render(); emit(); return }
        const hit = R.cells(state, barrier).find((x) => x.mask[Math.round(v.y) * W + Math.round(v.x)])
        if (hit) { push(); state.shades = state.shades.filter((s) => !(s.q === hit.q && s.p === hit.p)); render(); emit() }
    }

    // label menu
    function closeMenu() { if (menu) { menu.remove(); menu = null } }
    function openMenu(ch) {
        closeMenu()
        const kind = ch.dataset.kind, k = ch.dataset.key
        const titles = { axisX: 'Horizontal axis', axisY: 'Vertical axis', curve: 'Curve', price: 'Price label', qty: 'Quantity label' }
        const help = setup.labelHelp || {}
        menu = document.createElement('div'); menu.className = 'gb-menu'; menu.setAttribute('role', 'menu')
        menu.innerHTML = `<div class="gb-menu-title">${titles[kind]}</div>` +
            (setup.labels[kind] || []).map((o) => `<button type="button" role="menuitem" data-v="${esc(o)}">${labelHtml(o)}${help[o] ? ` <span class="gb-menu-help">(${esc(help[o])})</span>` : ''}</button>`).join('') +
            `<button type="button" role="menuitem" class="gb-menu-clear" data-v="">Clear label</button>`
        graphEl.appendChild(menu)
        const gr = graphEl.getBoundingClientRect(), cr = ch.getBoundingClientRect()
        const mw = menu.offsetWidth, mh = menu.offsetHeight
        const left = Math.max(0, Math.min(cr.left - gr.left, gr.width - mw))
        let top = cr.bottom - gr.top + 6
        if (top + mh > gr.height + 80) top = Math.max(-40, cr.top - gr.top - mh - 6)
        menu.style.left = left + 'px'; menu.style.top = top + 'px'
        menu.addEventListener('click', (ev) => {
            const b = ev.target.closest('button'); if (!b) return
            const val = b.dataset.v || null
            push()
            if (kind === 'axisX') state.axes.x = val
            else if (kind === 'axisY') state.axes.y = val
            else if (kind === 'curve') state.curves.find((c) => c.id === k).label = val
            else if (kind === 'price') { if (val) state.priceLabels[k] = val; else delete state.priceLabels[k] }
            else if (kind === 'qty') { if (val) state.qtyLabels[k] = val; else delete state.qtyLabels[k] }
            closeMenu(); render(); emit()
        })
        menu.querySelector('button').focus()
    }
    const onDocDown = (e) => { if (menu && !menu.contains(e.target) && !e.target.closest('.gb-chip')) closeMenu() }
    const onKey = (e) => {
        if (e.key === 'Escape') closeMenu()
        const ch = e.target.closest && e.target.closest('.gb-chip')
        if (ch && root.contains(ch) && !readOnly && (e.key === 'Enter' || e.key === ' ')) { e.preventDefault(); openMenu(ch) }
    }
    document.addEventListener('pointerdown', onDocDown)
    document.addEventListener('keydown', onKey)
    let lastFS = 0
    const ro = new ResizeObserver(() => { sizeText(); if (Math.abs(FS - lastFS) > 0.5) { lastFS = FS; closeMenu(); render() } })
    ro.observe(svg)
    const mq = matchMedia('(prefers-color-scheme: dark)')
    mq.addEventListener('change', render)

    setTool('mark')
    render()

    return {
        getState: () => JSON.parse(JSON.stringify(state)),
        setState: (s) => { state = s ? JSON.parse(JSON.stringify(s)) : freshState(setup); history = []; closeMenu(); render() },
        setReadOnly: (v) => { readOnly = v; closeMenu(); setTool(tool); render() },
        destroy: () => {
            closeMenu(); ro.disconnect(); mq.removeEventListener('change', render)
            document.removeEventListener('pointerdown', onDocDown); document.removeEventListener('keydown', onKey)
            root.innerHTML = ''
        },
    }
}
