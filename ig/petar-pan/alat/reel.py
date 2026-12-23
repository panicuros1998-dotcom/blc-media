# Animirani rils: scena.html ima window.render(t) i window.DUR; python3 pp/reel.py scena.html izlaz.mp4
import sys,base64,subprocess,os
from playwright.sync_api import sync_playwright
src,out=map(os.path.abspath,sys.argv[1:3]);FPS=30
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files']);g=b.new_page(viewport={'width':1080,'height':1920});g.goto('file://'+src)
    g.evaluate("Promise.all(['700','500','400'].map(w=>document.fonts.load(w+' 50px P','čćšžđ')))")
    d=g.evaluate('DUR')
    f=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-c:v','mjpeg','-r',str(FPS),'-i','-','-f','lavfi','-i','anullsrc=r=44100:cl=stereo','-shortest','-c:v','libx264','-crf','18','-vf','scale=out_color_matrix=bt709:out_range=tv','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','aac','-movflags','+faststart',out],stdin=subprocess.PIPE)
    for i in range(int(d*FPS)):
        f.stdin.write(base64.b64decode(g.evaluate("t=>{render(t);return document.querySelector('canvas').toDataURL('image/jpeg',.95).split(',')[1]}",i/FPS)))
    f.stdin.close();f.wait();b.close()
