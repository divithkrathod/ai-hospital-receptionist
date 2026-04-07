import forms from "@tailwindcss/forms";

/** @type {import('tailwindcss').Config} */
export default {
  content: ["./index.html", "./src/**/*.{js,jsx}"],
  theme: {
    extend: {
      colors: {
        hospital: {
          primary: "#1a6b8a",
          secondary: "#e8f4f8",
          accent: "#f0f9ff",
        },
        ward: {
          general: "#22c55e",
          emergency: "#ef4444",
          mental: "#a855f7",
        },
      },
    },
  },
  plugins: [forms],
};
