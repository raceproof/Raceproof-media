# Builds self-contained HTML figure snippets (EN/ES) for blog 09, plus a preview page.
# Same structure and class names as blogs 01 to 08; Heat pillar color #B83C0B, heat-soft #FCE7DC.
import html
PC, PC2 = '#B83C0B', '#FCE7DC'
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
 'ely': '<a href="https://doi.org/10.1249/mss.0b013e31802d3aba">Ely et al. 2007</a>',
 'elhelou': '<a href="https://doi.org/10.1371/journal.pone.0037407">El Helou et al. 2012</a>',
 'sakamoto': '<a href="https://doi.org/10.1249/MSS.0000000000004048">Sakamoto et al. 2026</a>',
 'hunter': '<a href="https://doi.org/10.1111/sms.70394">Hunter et al. 2026</a>',
}
T = {
 'en': dict(
  f1t='Marathon times slip as WBGT rises', f1s='How far the top 3 finishers were from the course record, by race-day WBGT band (°C), across 7 US marathons',
  f1r=[('5.1 to 10°C','men',1.7,'1.7%','pc',None),('5.1 to 10°C','women',3.2,'3.2%','ref',None),
       ('10.1 to 15°C','men',2.5,'2.5%','pc',None),('10.1 to 15°C','women',3.2,'3.2%','ref',None),
       ('15.1 to 20°C','men',3.3,'3.3%','pc',None),('15.1 to 20°C','women',3.8,'3.8%','ref',None),
       ('20.1 to 25°C','men',4.5,'4.5%','pc',None),('20.1 to 25°C','women',5.4,'5.4%','ref',None)],
  f1ax='Percent slower than the course record',
  f1c=f'Source: {L["ely"]}, read from the abstract. Observational, so links, not proof. The trend was significant for men, not for women. Runners further back slowed more, but their figures are not in the abstract.',
  tabh1=['WBGT band','Group','Slower than course record'],
  f2t='What heat and humidity did on race day', f2s='Numbers from two observational race studies',
  f2cards=[('30.74%','did not finish the 2007 Chicago Marathon, at 25°C','El Helou et al. 2012','res'),
           ('19%','of measured half marathon runners peaked above 40°C core temperature','27.2°C, 87% humidity',''),
           ('3.8 to 9.9°C','best marathon temperatures, depending on level','1,791,972 finishes','')],
  f2c=f'Sources: {L["elhelou"]} (60 races, 2001 to 2010, race-level weather); {L["sakamoto"]} (one hot, humid race; runners living in a tropical climate). Links, not proof.',
  tabh2=['Number','Finding','Detail'],
  f3t='In the warm, the late race costs more', f3s='10 trained runners, 90 min at 19°C and at 30°C, both at 40% humidity',
  f3r=[('Running economy','worse from minute 15 to 90, 19°C',1.7,'1.7%','ref',None),('Running economy','worse from minute 15 to 90, 30°C',5.4,'5.4%','pc',None),
       ('Final test speed','drop, 19°C',6.8,'6.8%','ref',None),('Final test speed','drop, 30°C',12.1,'12.1%','pc',None)],
  f3ax='Percent change for the worse',
  f3c=f'Source: {L["hunter"]}. Randomized crossover in a lab, dry heat, runners not used to heat. Small sample.',
  tabh3=['Measure','Condition','Change'],
 ),
 'es': dict(
  f1t='Los tiempos de maratón empeoran cuando sube el WBGT', f1s='A qué distancia del récord del recorrido quedaron los 3 primeros, según el rango de WBGT del día (°C), en 7 maratones de Estados Unidos',
  f1r=[('5.1 a 10°C','hombres',1.7,'1.7%','pc',None),('5.1 a 10°C','mujeres',3.2,'3.2%','ref',None),
       ('10.1 a 15°C','hombres',2.5,'2.5%','pc',None),('10.1 a 15°C','mujeres',3.2,'3.2%','ref',None),
       ('15.1 a 20°C','hombres',3.3,'3.3%','pc',None),('15.1 a 20°C','mujeres',3.8,'3.8%','ref',None),
       ('20.1 a 25°C','hombres',4.5,'4.5%','pc',None),('20.1 a 25°C','mujeres',5.4,'5.4%','ref',None)],
  f1ax='Porcentaje más lento que el récord del recorrido',
  f1c=f'Fuente: {L["ely"]}, leído del resumen. Es observacional: son relaciones, no pruebas. La tendencia fue significativa en hombres, no en mujeres. Los corredores más atrás se frenaron más, pero sus cifras no están en el resumen.',
  tabh1=['Rango de WBGT','Grupo','Más lento que el récord'],
  f2t='Lo que hicieron el calor y la humedad el día de la carrera', f2s='Cifras de dos estudios observacionales en carreras',
  f2cards=[('30.74%','no terminó el Maratón de Chicago 2007, a 25°C','El Helou et al. 2012','res'),
           ('19%','de los corredores medidos en el medio maratón pasó de 40°C de temperatura central','27.2°C, 87% de humedad',''),
           ('3.8 a 9.9°C','mejores temperaturas para el maratón, según el nivel','1,791,972 llegadas','')],
  f2c=f'Fuentes: {L["elhelou"]} (60 carreras, 2001 a 2010, clima por carrera); {L["sakamoto"]} (una carrera calurosa y húmeda; corredores que viven en clima tropical). Relaciones, no pruebas.',
  tabh2=['Número','Hallazgo','Detalle'],
  f3t='Con calor, el final de la carrera cuesta más', f3s='10 corredores entrenados, 90 min a 19°C y a 30°C, ambos con 40% de humedad',
  f3r=[('Economía de carrera','peor del minuto 15 al 90, 19°C',1.7,'1.7%','ref',None),('Economía de carrera','peor del minuto 15 al 90, 30°C',5.4,'5.4%','pc',None),
       ('Velocidad en la prueba final','caída, 19°C',6.8,'6.8%','ref',None),('Velocidad en la prueba final','caída, 30°C',12.1,'12.1%','pc',None)],
  f3ax='Porcentaje de cambio a peor',
  f3c=f'Fuente: {L["hunter"]}. Ensayo cruzado aleatorizado en laboratorio, calor seco, corredores sin adaptación al calor. Muestra pequeña.',
  tabh3=['Medida','Condición','Cambio'],
 )}

def cards(t, key, extra=''):
    return f'<div class="rp-cards{extra}" aria-hidden="true">' + ''.join(f'<div class="rp-card{" rp-res" if k else ""}"><b>{n}</b><span>{d}</span>{f"<small>{s}</small>" if s else ""}</div>' for n, d, s, k in t[key]) + '</div>'

def fig1(t):
    body = bars(t['f1r'], 0, 6, [0, 1, 2, 3, 4, 5, 6], lambda x: f'{x}%' if x % 2 == 0 else '')
    return f'<figure class="rp-fig" aria-label="{html.escape(t["f1t"])}"><h4>{t["f1t"]}</h4><p class="rp-sub">{t["f1s"]}</p><div aria-hidden="true">{body}<p class="rp-axl">{t["f1ax"]}</p></div>' + \
      table(t['f1s'], t['tabh1'], [(a, b, l) for a, b, v, l, k, w in t['f1r']]) + f'<figcaption>{t["f1c"]}</figcaption></figure>'

def fig2(t):
    return f'<figure class="rp-fig" aria-label="{html.escape(t["f2t"])}"><h4>{t["f2t"]}</h4><p class="rp-sub">{t["f2s"]}</p>{cards(t,"f2cards"," rp-c3")}' + \
      table(t['f2s'], t['tabh2'], [(n, d, s) for n, d, s, k in t['f2cards']]) + f'<figcaption>{t["f2c"]}</figcaption></figure>'

def fig3(t):
    body = bars(t['f3r'], 0, 14, [0, 2, 4, 6, 8, 10, 12, 14], lambda x: f'{x}%' if x in (0, 4, 8, 12) else '')
    return f'<figure class="rp-fig" aria-label="{html.escape(t["f3t"])}"><h4>{t["f3t"]}</h4><p class="rp-sub">{t["f3s"]}</p><div aria-hidden="true">{body}<p class="rp-axl">{t["f3ax"]}</p></div>' + \
      table(t['f3s'], t['tabh3'], [(a, b, l) for a, b, v, l, k, w in t['f3r']]) + f'<figcaption>{t["f3c"]}</figcaption></figure>'

FIGS = [('fig1-ely-wbgt', fig1), ('fig2-heat-risk', fig2), ('fig3-late-race', fig3)]
out = {}
for Lg in ('en', 'es'):
    for name, fn in FIGS:
        snip = fn(T[Lg])
        open(f'{name}-{Lg}.html', 'w').write(CSS + '\n' + snip + '\n')
        out[(name, Lg)] = snip
prev = '<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Blog 09 figures</title><link rel="stylesheet" href="../../../../assets/fonts/fonts.css">' + CSS + \
 '<style>body{margin:0;background:#F4F2ED;font-family:Inter,sans-serif}main{max-width:720px;margin:0 auto;padding:24px 16px}h2{font-family:"Inter Display",Inter;margin:40px 0 0}</style></head><body><main>'
for Lg in ('en', 'es'):
    prev += f'<h2>{Lg.upper()}</h2>' + ''.join(out[(n, Lg)] for n, _ in FIGS)
open('preview.html', 'w').write(prev + '</main></body></html>')
print('ok')
