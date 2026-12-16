npx esbuild src/boot.js --bundle ${MIN---minify} --format=iife --target=safari16 --loader:.bin=binary --outfile=site/game.js 2>&1 | tail -8
