import type { Config } from "tailwindcss";

const config: Config = {
  content: ["./app/**/*.{ts,tsx}", "./components/**/*.{ts,tsx}"],
  theme: {
    extend: {
      colors: {
        ink: "#102338",
        teal: "#087f8c",
        ember: "#e8884a",
        mist: "#f3f7f8"
      }
    }
  },
  plugins: []
};

export default config;
