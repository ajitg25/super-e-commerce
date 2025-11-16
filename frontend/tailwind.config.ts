import type { Config } from 'tailwindcss'

const config: Config = {
  content: [
    './pages/**/*.{js,ts,jsx,tsx,mdx}',
    './components/**/*.{js,ts,jsx,tsx,mdx}',
    './app/**/*.{js,ts,jsx,tsx,mdx}',
  ],
  theme: {
    extend: {
      colors: {
        zepto: '#8B5CF6',
        swiggy: '#FC8019',
        blinkit: '#F8CB46',
      },
    },
  },
  plugins: [],
}
export default config

