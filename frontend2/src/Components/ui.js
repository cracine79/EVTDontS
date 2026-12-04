// Shared look-and-feel helpers for the app, matching the public (server-rendered) pages.

// Unit colors come from the theme in src/index.css (--uN fill, --uN-ink text on the fill,
// --uN-text text on the page), with the API's colors (backend/public.py UNIT_THEME) as fallbacks.
// No unit: the blue of unit 4.
const FALLBACK_UNIT = { number: 4, color: '#4CC2F5', text: '#111', light: '#4CC2F5' }

// Inline CSS variables used by .unit-bg / .unit-text / .unit-border / .unit-ring
export const unitStyle = (unit) => {
    const u = unit || FALLBACK_UNIT
    const color = u.color || FALLBACK_UNIT.color, text = u.text || '#111', light = u.light || color
    const n = u.number
    if (!n) return { '--unit': color, '--unit-text': text, '--unit-light': light }
    return { '--unit': `var(--u${n}, ${color})`, '--unit-text': `var(--u${n}-ink, ${text})`, '--unit-light': `var(--u${n}-text, ${light})` }
}

// Chapter quiz grades: green 85%+ / yellow 60%+ / pink. gradeColor fills shapes; gradeText colors words on the page.
const gradeUnit = (grade) => grade >= 85 ? 2 : grade >= 60 ? 1 : 3
export const gradeColor = (grade) => `var(--u${gradeUnit(grade)})`
export const gradeText = (grade) => `var(--u${gradeUnit(grade)}-text)`

// Topic mastery status colors and labels (backend/mastery.py statuses): color fills bars, text colors words
export const MASTERY = {
    mastered: { color: 'var(--u2)', text: 'var(--u2-text)', label: 'Mastered' },
    getting_there: { color: 'var(--u1)', text: 'var(--u1-text)', label: 'Getting there' },
    needs_work: { color: 'var(--u5)', text: 'var(--u5-text)', label: 'Needs work' },
}

// The joke levels used across the app
export const masteryJoke = (percent) => {
    if (percent === null || percent === undefined) return 'Not yet started'
    if (percent > 80) return 'Econo-ninja-level'
    if (percent > 70) return 'Fiscal Phenom'
    if (percent > 60) return 'Curve Whisperer'
    if (percent > 50) return 'Sort of Chart Challenged'
    if (percent > 0) return 'A bit Econ-fused'
    return 'Not yet started'
}

// "1.5 Absolute and Comparative Advantage" -> ["1.5", "Absolute and Comparative Advantage"]
export const splitChapterName = (name = '') => {
    const [num, ...rest] = name.split(' ')
    return rest.length ? [num, rest.join(' ')] : ['', name]
}

// Public video page (full page load; it's server-rendered)
export const videoPageUrl = (chapter) => chapter?.slug ? `/videos/${encodeURIComponent(chapter.slug)}` : '/videos'
export const goToVideoPage = (chapter) => window.location.assign(videoPageUrl(chapter))
export const goToLibrary = () => window.location.assign('/videos')

export const thumbUrl = (chapter, size = 'hqdefault') => chapter?.yt ? `https://i.ytimg.com/vi/${chapter.yt}/${size}.jpg` : null
