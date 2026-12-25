The banner is one WebGL shader (`dawn.html`): seven mountain ridges, mist and a sunrise, all drawn with noise.

Needs Chrome, `npm install playwright-core`, and Hanken Grotesk saved here as `HankenGrotesk.ttf`.

    node shot.mjs 3168 792 .60 1 linkedin.jpg linkedin.txt
    mkdir f && node shot.mjs 1400 525 .72 144 f/a github.txt
    ffmpeg -framerate 16 -i f/a%03d.jpg -c:v libwebp_anim -vf scale=1100:-2,noise=alls=2:allf=0 -q:v 91 -loop 0 ../banner.webp
