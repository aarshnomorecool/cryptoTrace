/** @type {import('tailwindcss').Config} */
export default {
  content: ["./index.html", "./src/**/*.{js,jsx}"],
  theme: {
    extend: {
      colors: {
        brand: {
          50: "#f2f8f7",
          100: "#dcefeb",
          500: "#0f766e",
          700: "#115e59",
          900: "#0b3e3a"
        },
        danger: "#c2410c"
      },
      boxShadow: {
        panel: "0 15px 40px rgba(15, 23, 42, 0.18)"
      }
    },
  },
  plugins: [],
};
