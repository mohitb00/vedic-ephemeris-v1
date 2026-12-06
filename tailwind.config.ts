import type { Config } from 'tailwindcss';
const config: Config = { content: ['./app/**/*.{js,ts,jsx,tsx,mdx}','./components/**/*.{js,ts,jsx,tsx,mdx}'], theme: { extend: { colors: { ink:'#080D18', panel:'#101827', gold:'#D8B56D', muted:'#94A3B8' }, boxShadow: { glow:'0 0 40px rgba(216,181,109,.10)' } } }, plugins: [] };
export default config;
