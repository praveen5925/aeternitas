/** @type {import('tailwindcss').Config} */
export default {
  content: ['./index.html', './src/**/*.{js,ts,jsx,tsx}'],
  theme: {
    extend: {
      colors: {
        cream: '#FFF8F0',
        gold: '#D4AF37',
        'gold-light': '#F0D68A',
        'gold-dark': '#B8960C',
        maroon: '#800020',
        'maroon-dark': '#5C0015',
        'maroon-light': '#A0002A',
        luxury: '#1A1A2E',
        'luxury-light': '#2D2D44',
      },
      fontFamily: {
        serif: ['Playfair Display', 'Georgia', 'serif'],
        sans: ['Poppins', 'Segoe UI', 'sans-serif'],
      },
    },
  },
  plugins: [],
};
