/** @type {import('tailwindcss').Config} */
module.exports = {
  content: ["./index.html", "./js/**/*.js"],
  theme: {
    extend: {
      colors: {
        igblue: { DEFAULT: '#1B4F9C', dark: '#0f3370', deep: '#091f4a', light: '#3367c0' },
        igred: { DEFAULT: '#CC1E1E', dark: '#a81818', light: '#e03030' },
        igold: '#F0B429', red: '#c0281e',
        'red-dark': '#961f17',
        'red-deeper': '#7a1710',
        'red-light': '#e84235',
        'red-pale': '#fdf0ef',
        dark: '#1a1a1a',
        'grey-dark': '#2e2e2e',
        grey: '#555555',
        'grey-light': '#888888',
        border: '#e0e0e0',
        gold: '#f5a623',
        'off-white': '#f5f5f5',
      },
      fontFamily: {
        sans: ['Montserrat', 'sans-serif'],
        display: ['Merriweather', 'serif'],
      },
      backgroundImage: {
        'hero-img': "linear-gradient(105deg,rgba(9,31,74,.93) 0%,rgba(15,51,112,.87) 42%,rgba(9,31,74,.65) 100%),url('https://images.unsplash.com/photo-1562774053-701939374585?w=1600&q=80&auto=format&fit=crop')",
        'campus-img': "linear-gradient(135deg,rgba(15,51,112,.7) 0%,rgba(9,31,74,.5) 100%),url('https://images.unsplash.com/photo-1523050854058-8df90110c9f1?w=900&q=80&auto=format&fit=crop')",
      },
      boxShadow: {
        'form': '0 28px 80px rgba(0,0,0,.32)',
        'card': '0 8px 32px rgba(27,79,156,.1)',
        'btn': '0 6px 20px rgba(204,30,30,.38)',
        'float': '0 6px 24px rgba(204,30,30,.45)',
      },
      keyframes: {
        'pulse-ring': {
          '0%': { boxShadow: '0 0 0 0 rgba(204,30,30,.55)' },
          '70%': { boxShadow: '0 0 0 14px rgba(204,30,30,0)' },
          '100%': { boxShadow: '0 0 0 0 rgba(204,30,30,0)' },
        },
        fadeUp: {
          from: { opacity: '0', transform: 'translateY(22px)' },
          to: { opacity: '1', transform: 'translateY(0)' },
        },
      },
      animation: {
        'pulse-ring': 'pulse-ring 2s infinite',
        'fadeUp': 'fadeUp .55s ease both',
      },
    },
  },
};
