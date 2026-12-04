/** @type {import('tailwindcss').Config} */
export default {
  
  content: [ "./index.html",
            "./src/**/*.{js,ts,jsx,tsx}",
            "../backend/templates/**/*.html",],
  theme: {
    extend: {
      // Theme colors, defined as CSS variables in src/index.css. Pages with <html class="themed">
      // get the light (A) or dark (C) palette from the computer's setting; others keep today's colors.
      colors: {
        page: 'var(--page)',
        band: 'var(--band)',
        surface: 'var(--surface)',
        ink: 'var(--ink)',
        muted: 'var(--muted)',
        line: 'var(--line)',
        accent: 'var(--accent)',
        'accent-ink': 'var(--accent-ink)',
        link: 'var(--link)',
        hl: 'var(--hl)',
        nav: 'var(--nav)',
        'nav-ink': 'var(--nav-ink)',
        'nav-hover': 'var(--nav-hover)',
        'nav-active': 'var(--nav-active)',
        'nav-dim': 'var(--nav-dim)',
        'nav-line': 'var(--nav-line)',
        hover: 'var(--hover)',
        track: 'var(--track)',
        well: 'var(--well)',
        'well-hover': 'var(--well-hover)',
        'switch-off': 'var(--switch-off)',
        // Status colors (themed pages only): fills, and -text versions readable on the page
        good: 'var(--u2)', 'good-text': 'var(--u2-text)',      // green: mastered, right answers, 85%+
        bad: 'var(--u3)', 'bad-text': 'var(--u3-text)',        // pink: wrong answers, errors, under 60%
        warn: 'var(--u5)', 'warn-text': 'var(--u5-text)',      // orange: needs work, the Gauntlet
        info: 'var(--u4)', 'info-text': 'var(--u4-text)',      // blue: refreshers due
        fun: 'var(--u6)', 'fun-text': 'var(--u6-text)',        // purple: choose-your-own quizzes
        'accent-text': 'var(--u1-text)',                       // yellow as text on the page
      },
      margin: {
        '5p': '5%',
        '10p': '10%',
        '15p': '15%',
        '20p': '20%',
      },
      fontSize: {
        'xxs': '0.625rem', // This is equivalent to 10px (0.625rem * 16 = 10px)
      }, keyframes: {
        shine: {
          "0%": { opacity: "0", left: "-20%" },
          "50%": { opacity: "1" },
          "100%": { opacity: "0", left: "120%" },
        },
      },
      animation: {
        shine: "shine 0.5s linear",
      },
    }, 

  },
  plugins: [],
}

