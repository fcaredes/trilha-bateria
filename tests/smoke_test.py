"""Teste de fumaça do app em tamanho de celular (390×844).
Uso:
  python tests/smoke_test.py          # trilha, todas as lições dos 20 níveis, player, praticar, metrônomo, eu, pais
  python tests/smoke_test.py --mic    # também confere a escuta: tests/batidas.wav (batidas a 80 bpm) no microfone falso
Screenshots ficam em tests/out/. Sai com código 1 se houver erro de JavaScript."""
import asyncio, functools, http.server, os, sys, threading
from playwright.async_api import async_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'out')
WAV = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'batidas.wav')
PORT = 8766
KEY = 'trilha-bateria-v1'


def serve():
    h = functools.partial(http.server.SimpleHTTPRequestHandler, directory=ROOT)
    http.server.ThreadingHTTPServer.allow_reuse_address = True
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', PORT), h)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv


async def set_state(pg, block, extra=''):
    await pg.evaluate(f"localStorage.setItem('{KEY}',JSON.stringify({{name:'Teste',pin:'1234',earTip:1,block:{block},lv:{{1:'2026-01-01'}}{extra}}}))")
    await pg.reload(); await pg.wait_for_timeout(300)


async def shot(pg, name):
    await pg.screenshot(path=f'{OUT}/{name}.png')


async def quit_lesson(pg):
    await pg.evaluate("T.A.quitok()"); await pg.wait_for_timeout(100)


async def main(mic):
    os.makedirs(OUT, exist_ok=True)
    args = ['--autoplay-policy=no-user-gesture-required']
    if mic:
        args += ['--use-fake-ui-for-media-stream', '--use-fake-device-for-media-stream', f'--use-file-for-fake-audio-capture={WAV}']
    errs = []
    async with async_playwright() as p:
        b = await p.chromium.launch(args=args)
        pg = await b.new_page(viewport={'width': 390, 'height': 844})
        pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.goto(f'http://127.0.0.1:{PORT}/index.html?test')
        await pg.evaluate("localStorage.clear()"); await pg.reload(); await pg.wait_for_timeout(300)
        await shot(pg, '00_cadastro')
        await set_state(pg, 1)
        await shot(pg, '01_trilha')
        # lição de rudimento: demonstração tocando
        await pg.evaluate("T.A.node('m:s1')"); await pg.wait_for_timeout(200)
        await shot(pg, '02_rud_pronto')
        await pg.click('[data-act=pgo]'); await pg.wait_for_timeout(3200)
        await shot(pg, '03_rud_tocando'); await quit_lesson(pg)
        # levada: demonstração e partitura
        await pg.evaluate("T.A.node('g:rk2')"); await pg.wait_for_timeout(200)
        await pg.click('[data-act=pgo]'); await pg.wait_for_timeout(3600)
        await shot(pg, '04_levada_kit')
        await pg.evaluate("T.A.pstop();T.A.pview('staff')"); await pg.wait_for_timeout(100)
        await pg.click('[data-act=pgo]'); await pg.wait_for_timeout(3600)
        await shot(pg, '05_levada_partitura'); await pg.evaluate("T.A.pstop();T.A.pview('kit')"); await quit_lesson(pg)
        # virada
        await pg.evaluate("T.A.node('f:f2')"); await pg.wait_for_timeout(200)
        await pg.click('[data-act=skipgo]'); await pg.wait_for_timeout(9500)
        await shot(pg, '06_virada'); await quit_lesson(pg)
        # leitura
        await pg.evaluate("T.A.node('l:l1')"); await pg.wait_for_timeout(200); await shot(pg, '07_leitura_info')
        await pg.evaluate("T.A.next()"); await pg.wait_for_timeout(100); await shot(pg, '08_leitura_linha'); await quit_lesson(pg)
        # todas as lições de todos os níveis abrem, mudam de passo e terminam sem erro
        await set_state(pg, 20, ",comp:[]")
        keys = await pg.evaluate("""(()=>{const out=[];for(let b=1;b<=20;b++){T.S.block=b;T.A.go('home');
          document.querySelectorAll('.path .node').forEach(e=>{const k=e.dataset.arg;if(k&&k!=='v'&&!out.includes(k))out.push(k)})}T.S.block=20;return out})()""")
        for k in keys:
            await pg.evaluate(f"T.A.node({k!r})")
            steps = await pg.evaluate("T.UI.les?T.UI.les.steps.length:0")
            for i in range(steps):
                await pg.evaluate("(()=>{const L=T.UI.les;if(!L||L.done)return;const s=L.steps[L.i];if(s.t==='quiz'){const Q=L.quiz;for(let i=0;i<10;i++){T.A.qans(0);T.A.qnext()}return}if(s.t==='ear'){T.A.earans(0)}if(s.t==='mont'){T.A.mtog('S3');T.A.mplay()}T.A.pass()})()")
                await pg.wait_for_timeout(20)
            await pg.evaluate("document.querySelectorAll('[data-act=close]').forEach(b=>b.click());T.A.home()")
        print('lições percorridas:', len(keys))
        await pg.evaluate("T.A.node('c:')"); await pg.wait_for_timeout(100); await shot(pg, '09_monte'); await quit_lesson(pg)
        await pg.evaluate("T.A.node('o:est2')"); await pg.wait_for_timeout(100); await pg.evaluate("T.A.next()"); await pg.evaluate("T.A.earans(0)"); await shot(pg, '10_ouvido'); await quit_lesson(pg)
        await pg.evaluate("T.A.node('q')"); await pg.wait_for_timeout(100); await shot(pg, '11_quiz'); await quit_lesson(pg)
        await pg.evaluate("T.A.node('d')"); await pg.wait_for_timeout(100); await shot(pg, '12_treino_aquecimento'); await quit_lesson(pg)
        # telas
        await pg.evaluate("T.A.go('home')"); await pg.wait_for_timeout(200); await shot(pg, '13_trilha_n20')
        await pg.evaluate("T.A.go('prac')"); await shot(pg, '14_praticar')
        await pg.evaluate("T.A.popen('g:sb3')"); await pg.click('#ptg'); await pg.wait_for_timeout(3000); await shot(pg, '15_praticar_samba'); await pg.click('#ptg'); await pg.evaluate("T.A.pexit()")
        await pg.evaluate("T.A.go('metro')"); await pg.click('#ptg'); await pg.wait_for_timeout(1200); await shot(pg, '16_metronomo'); await pg.click('#ptg')
        await pg.evaluate("T.A.go('eu')"); await pg.wait_for_timeout(200); await shot(pg, '17_eu')
        await pg.evaluate("T.A.go('prova')"); await shot(pg, '18_prova')
        if mic:
            await set_state(pg, 1, ",mic:1")
            await pg.evaluate("T.A.node('g:rk2')"); await pg.evaluate("T.A.next()"); await pg.wait_for_timeout(200)
            await pg.click('[data-act=pgo]'); await pg.wait_for_timeout(16000)
            res = await pg.evaluate("T.P.res"); print("escuta: % no tempo =", res, await pg.evaluate("[T.MIC.ons.length,T.MIC.thr,T.MIC.floor,T.P.bpm,T.P.exp&&T.P.exp.length,T.P.stepDur,T.MIC.err]"))
            await shot(pg, '19_mic_resultado')
            if res is None or res < 70:
                errs.append(f'escuta não reconheceu as batidas ({res})')
        await b.close()
    if errs:
        print('ERROS:', *errs, sep='\n  '); sys.exit(1)
    print('OK — screenshots em', OUT)


if __name__ == '__main__':
    mic = '--mic' in sys.argv
    if mic and not os.path.exists(WAV):
        sys.exit('Rode antes: python tests/make_test_audio.py')
    srv = serve()
    try:
        asyncio.run(main(mic))
    finally:
        srv.shutdown()
