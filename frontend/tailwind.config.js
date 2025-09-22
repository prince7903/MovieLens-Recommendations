/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {
      colors: {
        'palette': {
          'lightbrown': '#f5f5dc',
          'darkbrown': '#8b4513',
        }
      }
    },
  },
  plugins: [],
}