/** @type {import('tailwindcss').Config} */

const Path = require("path");
const pwd = process.env.PWD;

const projectPaths = [
  Path.join(pwd, "./edward_donohue/templates/**/*.html"),
  Path.join(pwd, "../edward_donohue/templates/**/*.html"),
  Path.join(pwd, "../../edward_donohue/templates/**/*.html"),
  // add js file paths if you need
  Path.join(pwd, "./node_modules/flowbite/**/*.js"),
];

const contentPaths = [...projectPaths];
console.log(`tailwindcss will scan ${contentPaths}`);

const defaultTheme = require('tailwindcss/defaultTheme');

module.exports = {
  darkMode: 'media',
  content: contentPaths,
  theme: {
    extend: {
      // container: {
      //   padding: {
      //     DEFAULT: '6rem',
      //     sm: '2rem',
      //     md: '6rem',
      //     lg: '6rem',
      //     xl: '6rem',
      //     '2xl': '6rem',
      //   },
      // },
      screens: {
        xxs: '325px',
        ...defaultTheme.screens
      },
      fontSize: {
        xxs: '0.55rem',
        xsm: '0.60rem',
        s: "0.65rem",
      },
      fontFamily: {
        "graphik": ["'Graphic Trial'", "Helvetica", "Arial", "sans-serif"],
      },
      colors: {
        primary: "#008A00",
        primarydark: "#053805",
        footer: "#F9F9F9",
        font: "#444444",
        light: '#E2E2E2',
        body: '#FFFFFF',
        debug: "#636363",
        warning: '#ffab2d',
        info: "#56A4EC",
        danger: '#FF0000',
        success: "#34A853",
      },
      keyframes: {
        wiggle: {
            '0%, 100%': { transform: 'rotate(-9deg)' },
            '50%': { transform: 'rotate(9deg)' },
        },
      },
      animation: {
        wiggle: 'wiggle 1s ease-in-out infinite',
        'wiggle-slow': 'wiggle 2s linear infinite',
        'ping-slow': 'ping 1s linear infinite',
        'ping-slower': 'ping 2s linear infinite',
        'spin-slow': 'spin 2s linear infinite',
        'spin-slower': 'spin 3s linear infinite',
        'bounce-slow': 'bounce 3s linear infinite',
      }
    },
  },
  variants: {
    extend: {},
    scrollBar: ["rounded"],
  },
  plugins: [
    require('@tailwindcss/typography'),
    require('@tailwindcss/forms'),
    require('@tailwindcss/aspect-ratio'),
    require('tailwind-scrollbar-hide'),
    require('tailwind-scrollbar'),
    require("daisyui"),
  ],
  daisyui: {
    styled: true,
    themes: true,
    base: true,
    utils: true,
    logs: true,
    rtl: false,
    prefix: "",
    darkTheme: "dark",
  },
}

