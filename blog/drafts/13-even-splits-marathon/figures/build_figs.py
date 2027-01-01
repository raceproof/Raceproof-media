# Builds self-contained HTML figure snippets (EN/ES) for blog 13, plus a preview page.
# Same structure and class names as blogs 01 to 09; Pacing pillar color #008A6C, light tint #D4EDE6.
import html
PC, PC2 = '#008A6C', '#D4EDE6'
CSS = """<style>
.rp-fig{--ink:#15171A;--muted:#5B5F64;--line:#DDD9D0;--card:#FFFFFF;--pc:%s;--pc2:%s;--heat:#B83C0B;--ref:#A4A9AE;
 position:relative;margin:32px 0;padding:20px;background:var(--card);border:1px solid var(--line);border-radius:10px;font-family:Inter,system-ui,sans-serif;color:var(--ink)}
.rp-fig *{box-sizing:border-box}
.rp-fig h4{margin:0;font-family:"Inter Display",Inter,sans-serif;font-weight:800;font-size:20px;line-height:1.25;letter-spacing:-0.01em}
.rp-fig .rp-sub{margin:4px 0 16px;font-size:14px;color:var(--muted)}
.rp-fig .rp-row{display:grid;grid-template-columns:minmax(120px,40%%) 1fr;gap:10px;align-items:center;margin:10px 0}
.rp-fig .rp-lab{font-size:14px;font-weight:600;line-height:1.25}
.rp-fig .rp-lab small{display:block;font-weight:400;color:var(--muted);font-size:12px}
.rp-fig .rp-track{position:relative;height:24px}
.rp-fig .rp-grid{position:absolute;top:0;bottom:0;border-left:1px solid var(--line)}
.rp-fig .rp-bar{position:absolute;top:2px;height:20px;border-radius:0 4px 4px 0}
.rp-fig .rp-val{position:absolute;top:2px;line-height:20px;font-family:"JetBrains Mono",ui-monospace,monospace;font-size:12px;color:var(--ink);white-space:nowrap;padding-left:8px}
.rp-fig .rp-val.rp-left{padding-left:0;padding-right:8px;transform:translateX(-100%%);color:#FFFFFF}
.rp-fig .rp-axis{position:relative;height:18px;margin-left:calc(40%% + 10px);border-top:1px solid var(--line);font-family:"JetBrains Mono",ui-monospace,monospace;font-size:11px;color:var(--muted)}
.rp-fig .rp-axis span{position:absolute;top:3px;transform:translateX(-50%%);white-space:nowrap}
.rp-fig .rp-axis span:last-child{transform:translateX(-100%%)}
.rp-fig .rp-axl{margin:6px 0 0 calc(40%% + 10px);font-size:12px;color:var(--muted)}
.rp-fig .rp-cards{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}
.rp-fig .rp-cards.rp-c3{grid-template-columns:repeat(3,minmax(0,1fr))}
.rp-fig .rp-card{background:var(--pc2);border-radius:10px;padding:14px 16px}
.rp-fig .rp-card b{display:block;font-family:"Inter Display",Inter,sans-serif;font-weight:800;font-size:28px;line-height:1.1;letter-spacing:-0.02em;color:var(--pc)}
.rp-fig .rp-card span{display:block;margin-top:4px;font-size:14px;line-height:1.35;color:var(--ink)}
.rp-fig .rp-card small{display:block;margin-top:6px;font-size:12px;color:var(--muted)}
.rp-fig .rp-wh{position:absolute;top:11px;height:2px;background:var(--ink)}
.rp-fig .rp-wh:before,.rp-fig .rp-wh:after{content:"";position:absolute;top:-5px;width:2px;height:12px;background:var(--ink)}
.rp-fig .rp-wh:before{left:0}.rp-fig .rp-wh:after{right:0}
.rp-fig .rp-refl{position:absolute;top:-4px;bottom:-4px;border-left:2px solid var(--ink)}\n.rp-fig .rp-val{z-index:2}\n.rp-fig .rp-bar,.rp-fig .rp-wh{z-index:1}\n.rp-fig .rp-refl{z-index:0}\n.rp-fig .rp-refl ~ .rp-val:not(.rp-left):not(.rp-in){background:var(--card);padding-right:10px;margin-left:2px}
.rp-fig .rp-val.rp-in{color:#FFFFFF}\n.rp-fig .rp-card.rp-res{background:var(--pc)}.rp-fig .rp-card.rp-res b,.rp-fig .rp-card.rp-res span,.rp-fig .rp-card.rp-res small{color:#FFFFFF}
.rp-fig figcaption{margin-top:14px;padding-top:10px;border-top:1px solid var(--line);font-size:12px;line-height:1.5;color:var(--muted)}
.rp-fig figcaption a{color:var(--muted)}
.rp-fig .rp-sr{position:absolute;left:0;top:0;width:1px;height:1px;padding:0;margin:-1px;overflow:hidden;clip:rect(0 0 0 0);clip-path:inset(50%%);white-space:nowrap;border:0}
@media (max-width:480px){.rp-fig{padding:16px}.rp-fig h4{font-size:18px}.rp-fig .rp-row{grid-template-columns:132px 1fr}.rp-fig .rp-axis,.rp-fig .rp-axl{margin-left:142px}.rp-fig .rp-cards,.rp-fig .rp-cards.rp-c3{grid-template-columns:1fr}.rp-fig .rp-card b{font-size:24px}}
</style>""" % (PC, PC2)

def pct(v, lo, hi): return (v - lo) / (hi - lo) * 100

def axis(ticks, lo, hi, fmt):
    return '<div class="rp-axis">' + ''.join(f'<span style="left:{pct(t,lo,hi):.2f}%">{fmt(t)}</span>' for t in ticks) + '</div>'

def table(caption, head, rows):
    h = ''.join(f'<th>{html.escape(x)}</th>' for x in head)
    b = ''.join('<tr>' + ''.join(f'<td>{html.escape(str(c))}</td>' for c in r) + '</tr>' for r in rows)
    return f'<div class="rp-sr"><table><caption>{html.escape(caption)}</caption><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table></div>'

COL = {'pc': 'var(--pc)', 'ref': 'var(--ref)'}

def bars(rows, lo, hi, ticks, tickfmt, refline=None):
    out = ''
    grid = ''.join(f'<div class="rp-grid" style="left:{pct(x,lo,hi):.2f}%"></div>' for x in ticks)
    rl = f'<div class="rp-refl" style="left:{pct(refline,lo,hi):.2f}%"></div>' if refline is not None else ''
    for lab, small, v, label, kind, wh in rows:
        p = pct(v, lo, hi)
        whisk = ''
        lp = p
        if wh:
            a, b = pct(wh[0], lo, hi), pct(wh[1], lo, hi)
            whisk = f'<div class="rp-wh" style="left:{a:.2f}%;width:{b-a:.2f}%"></div>'
            lp = 0
        side = ' rp-left' if lp > 66 else (' rp-in' if wh else '')
        out += (f'<div class="rp-row"><div class="rp-lab">{lab}{f"<small>{small}</small>" if small else ""}</div>'
                f'<div class="rp-track" title="{html.escape(lab)}: {html.escape(label)}">{grid}{rl}'
                f'<div class="rp-bar" style="left:0;width:{max(p,0.6):.2f}%;background:{COL[kind]}"></div>{whisk}'
                f'<div class="rp-val{side}" style="left:{lp:.2f}%">{label}</div></div></div>')
    return out + axis(ticks, lo, hi, tickfmt)



L = {
 'dong': '<a href="https://doi.org/10.1371/journal.pone.0352808">Dong &amp; Li 2026</a>',
 'deaner': '<a href="https://doi.org/10.1249/MSS.0000000000000432">Deaner et al. 2015</a>',
 'staunton': '<a href="https://doi.org/10.1002/ejsc.70302">Staunton et al. 2026</a>',
}
T = {
 'en': dict(
  f1t='Faster finishers paced more evenly', f1s='Share of Boston Marathon finishers who ran an even pace, by finish time (78,912 finishers, 2015 to 2017)',
  f1r=[('Under 3:00','',82.0,'82.0%','pc',None),('3:30 to 4:30','',44.4,'44.4%','pc',None),('Over 4:30','',19.6,'19.6%','pc',None),('All finishers','',47.9,'47.9%','ref',None)],
  f1ax='Even pacers, % of group',
  f1c=f'Source: {L["dong"]}, observational analysis of split times. Boston qualifiers only, one net-downhill course, no training or weather data. Even pacing may mark fitness rather than cause speed.',
  tabh1=['Finish time','Note','Even pacers'],
  f2t='Most marathoners slow down', f2s='Second half against first half, and what a fast start was linked to',
  f2cards=[('15.6%','slower second half for men, on average','14 US marathons, 91,929 performances',''),
           ('11.7%','slower second half for women, on average','same races, 2011',''),
           ('26.6%','hit the wall after starting over 5% fast, against 1.5% of the others','Boston, 78,912 finishers','res')],
  f2c=f'Sources: {L["deaner"]} and {L["dong"]}, observational race data, links not proof. In Dong &amp; Li, hitting the wall means slowing more than 20% at the end.',
  tabh2=['Number','Finding','Detail'],
  f3t='Even pace and even effort drift apart', f3s='90-minute treadmill run at 70% of VO2max, 12 well-trained runners',
  f3cards=[('75.8% → 83.8%','heart rate, % of maximum, when speed was held fixed','start to end of the run','res'),
           ('5.83%','lower speed at 90 minutes when heart rate was held fixed','against the fixed-speed run','')],
  f3c=f'Source: {L["staunton"]}, randomized crossover lab study, one session per condition, cool room, no performance test.',
  tabh3=['Number','Finding','Detail'],
 ),
 'es': dict(
  f1t='Los más rápidos corrieron más parejo', f1s='Porcentaje de corredores del Maratón de Boston que corrieron a ritmo parejo, según su tiempo final (78,912 corredores, 2015 a 2017)',
  f1r=[('Menos de 3:00','',82.0,'82.0%','pc',None),('De 3:30 a 4:30','',44.4,'44.4%','pc',None),('Más de 4:30','',19.6,'19.6%','pc',None),('Todos','',47.9,'47.9%','ref',None)],
  f1ax='Ritmo parejo, % del grupo',
  f1c=f'Fuente: {L["dong"]}, análisis observacional de parciales. Solo clasificados a Boston, un recorrido con bajada neta, sin datos de entrenamiento ni de clima. Correr parejo puede ser señal de buena forma, no la causa del mejor tiempo.',
  tabh1=['Tiempo final','Nota','Ritmo parejo'],
  f2t='La mayoría de los maratonistas se frena', f2s='Segunda mitad frente a la primera, y con qué se asoció salir rápido',
  f2cards=[('15.6%','más lenta la segunda mitad en hombres, en promedio','14 maratones de Estados Unidos, 91,929 resultados',''),
           ('11.7%','más lenta la segunda mitad en mujeres, en promedio','las mismas carreras, 2011',''),
           ('26.6%','chocó con el muro tras salir más de 5% rápido, frente al 1.5% del resto','Boston, 78,912 corredores','res')],
  f2c=f'Fuentes: {L["deaner"]} y {L["dong"]}, datos observacionales de carreras: asociaciones, no pruebas. En Dong &amp; Li, chocar con el muro es frenarse más de 20% al final.',
  tabh2=['Número','Hallazgo','Detalle'],
  f3t='Ritmo parejo y esfuerzo parejo se separan', f3s='Corrida de 90 minutos en cinta al 70% del VO2max, 12 corredores bien entrenados',
  f3cards=[('75.8% → 83.8%','frecuencia cardíaca, % de la máxima, con la velocidad fija','del inicio al final de la corrida','res'),
           ('5.83%','menos velocidad a los 90 minutos con la frecuencia cardíaca fija','frente a la corrida a velocidad fija','')],
  f3c=f'Fuente: {L["staunton"]}, estudio cruzado y aleatorizado de laboratorio, una sesión por condición, sala fresca, sin prueba de rendimiento.',
  tabh3=['Número','Hallazgo','Detalle'],
 )}

def cards(t, key, extra=''):
    return f'<div class="rp-cards{extra}" aria-hidden="true">' + ''.join(f'<div class="rp-card{" rp-res" if k else ""}"><b>{n}</b><span>{d}</span>{f"<small>{s}</small>" if s else ""}</div>' for n, d, s, k in t[key]) + '</div>'

def barfig(t, n, lo, hi, ticks, fmt):
    body = bars(t[f'f{n}r'], lo, hi, ticks, fmt)
    return f'<figure class="rp-fig" aria-label="{html.escape(t[f"f{n}t"])}"><h4>{t[f"f{n}t"]}</h4><p class="rp-sub">{t[f"f{n}s"]}</p><div aria-hidden="true">{body}<p class="rp-axl">{t[f"f{n}ax"]}</p></div>' + \
      table(t[f'f{n}s'], t[f'tabh{n}'], [(a, b, l) for a, b, v, l, k, w in t[f'f{n}r']]) + f'<figcaption>{t[f"f{n}c"]}</figcaption></figure>'

def cardfig(t, n, extra):
    k = f'f{n}cards'
    return f'<figure class="rp-fig" aria-label="{html.escape(t[f"f{n}t"])}"><h4>{t[f"f{n}t"]}</h4><p class="rp-sub">{t[f"f{n}s"]}</p>{cards(t,k,extra)}' + \
      table(t[f'f{n}s'], t[f'tabh{n}'], [(a, html.unescape(d), html.unescape(s)) for a, d, s, kk in t[k]]) + f'<figcaption>{t[f"f{n}c"]}</figcaption></figure>'

def fig1(t): return barfig(t, 1, 0, 100, [0, 50, 100], lambda x: f'{x}%')
def fig2(t): return cardfig(t, 2, ' rp-c3')
def fig3(t): return cardfig(t, 3, '')

CSS = CSS.replace('</style>', '.rp-fig .rp-val:not(.rp-left):not(.rp-in){background:var(--card);padding-right:4px}\n</style>')
FIGS = [('fig1-even-by-finish', fig1), ('fig2-slowing', fig2), ('fig3-drift', fig3)]
out = {}
for Lg in ('en', 'es'):
    for name, fn in FIGS:
        snip = fn(T[Lg])
        open(f'{name}-{Lg}.html', 'w').write(CSS + '\n' + snip + '\n')
        out[(name, Lg)] = snip
prev = '<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Blog 13 figures</title><link rel="stylesheet" href="../../../../assets/fonts/fonts.css">' + CSS + \
 '<style>body{margin:0;background:#F4F2ED;font-family:Inter,sans-serif}main{max-width:720px;margin:0 auto;padding:24px 16px}h2{font-family:"Inter Display",Inter;margin:40px 0 0}</style></head><body><main>'
for Lg in ('en', 'es'):
    prev += f'<h2>{Lg.upper()}</h2>' + ''.join(out[(n, Lg)] for n, _ in FIGS)
open('preview.html', 'w').write(prev + '</main></body></html>')
print('ok')
