/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{vue,js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {
      colors: {
        amazon: {
           light: '#232f3e',
           dark: '#131921',
           orange: '#ff9900'
        }
      }
    },
  },
  plugins: [],
}
