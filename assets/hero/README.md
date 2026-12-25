The 3D banner is a wall of 15,960 blocks, drawn with three.js and saved frame by frame.

    npm install three playwright-core esbuild
    npx esbuild scene.js --bundle --outfile=out.js
    CH=/path/to/chrome FONT="HankenGrotesk[wght].ttf" node film.mjs all
    ffmpeg -framerate 20 -i fr/a%03d.jpg -c:v libwebp_anim -vf scale=1000:-2 -q:v 30 -loop 0 ../hero.webp
