/** @type {import('tailwindcss').Config} */
module.exports = {
	prefix: 'tw-',
	important: false,
	content: [
  "./*.html",
  "./pages/**/*.{html,js,jsx}",
  "./components/**/*.{html,js,jsx}",
  "./js/**/*.{html,js,jsx}",
],

	darkMode: 'class',
	theme: {
		extend: {
			 
			fontFamily: {
				poly: ['"poly"', "serif"],
			},
		},
	},
	plugins: [
		function({ addVariant }) {
			addVariant('firefox', ':-moz-any(&)')
		}
	],
}

