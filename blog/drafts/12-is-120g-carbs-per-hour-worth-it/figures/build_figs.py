# Builds self-contained HTML figure snippets (EN/ES) for blog 12, plus a preview page.
# Same structure and class names as blogs 01 to 09; Gut pillar color #1F5FAF, maintain tint #D6E2F1.
import html
PC, PC2 = '#1F5FAF', '#D6E2F1'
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
 'r25': '<a href="https://doi.org/10.1152/japplphysiol.00665.2025">Ravikanti et al. 2025</a>',
 'r26': '<a href="https://doi.org/10.1152/japplphysiol.90517.2026">Ravikanti et al. 2026</a>',
 'norte': '<a href="https://doi.org/10.1111/sms.70326">Norte et al. 2026</a>',
 'plews': '<a href="https://doi.org/10.1007/s40279-026-02462-z">Plews et al. 2026</a>',
 'viribay': '<a href="https://doi.org/10.3390/nu12051367">Viribay et al. 2020</a>',
}
T = {
 'en': dict(
  f1t='More carbs in, more carbs used', f1s='Carbs from the drink used in hour 2 of a lab run (g per minute), by dose. Elite and highly trained marathoners',
  f1r=[('Men, 120 g/h','8 elite men',1.68,'1.68 g/min','pc',None),('Men, 90 g/h','',1.31,'1.31 g/min','ref',None),('Men, 60 g/h','',0.89,'0.89 g/min','ref',None),
       ('Women, 120 g/h','8 highly trained and elite women',1.51,'1.51 g/min','pc',None),('Women, 90 g/h','',1.25,'1.25 g/min','ref',None),('Women, 60 g/h','',0.81,'0.81 g/min','ref',None)],
  f1ax='Drink carbs used, g per minute',
  f1c=f'Sources: {L["r25"]} and {L["r26"]}, lab trials, each runner took all three doses. No performance test. Gut symptoms were highest at 120 g/h in both. Science in Sport funded the 2025 study; its website says it ran the 2026 study (disclosures not seen).',
  tabh1=['Group and dose','Note','Drink carbs used'],
  f2t='More carbs held late power better', f2s='Critical power (watts) fresh and after 3 hours of cycling. 16 trained cyclists and triathletes',
  f2r=[('Fresh','before the ride',277,'277 W','ref',None),('Water','after 3 h',236,'236 W','ref',None),('60 g/h','after 3 h',257,'257 W','ref',None),('120 g/h','after 3 h',266,'266 W','pc',None)],
  f2ax='Critical power, watts',
  f2c=f'Source: {L["norte"]}, randomized crossover trial, 15 men and 1 woman, lab cycling after a carb load. Race time not measured.',
  tabh2=['Condition','Note','Critical power'],
  f3t='What 120 g/h did and did not show', f3s='Three numbers to weigh before you raise your intake',
  f3cards=[('30 g/h','roughly what went unused at 120 g/h in one study','expert review, efficiency about 76%','res'),
           ('Highest','gut symptoms at 120 g/h in both marathoner studies','8 elite men, 8 highly trained and elite women',''),
           ('155.9%','rise in a muscle damage marker at 120 g/h, against 963.4% at 90','race time did not differ','')],
  f3c=f'Sources: {L["plews"]} (expert opinion), {L["r25"]} and {L["r26"]} (lab trials), {L["viribay"]} (race trial, 6 or 7 elite men per group).',
  tabh3=['Number','Finding','Detail'],
 ),
 'es': dict(
  f1t='Más carbohidratos adentro, más aprovechados', f1s='Carbohidratos de la bebida usados en la hora 2 de una carrera en laboratorio (g por minuto), según la dosis. Maratonistas de élite y muy entrenados',
  f1r=[('Hombres, 120 g/h','8 hombres de élite',1.68,'1.68 g/min','pc',None),('Hombres, 90 g/h','',1.31,'1.31 g/min','ref',None),('Hombres, 60 g/h','',0.89,'0.89 g/min','ref',None),
       ('Mujeres, 120 g/h','8 mujeres muy entrenadas y de élite',1.51,'1.51 g/min','pc',None),('Mujeres, 90 g/h','',1.25,'1.25 g/min','ref',None),('Mujeres, 60 g/h','',0.81,'0.81 g/min','ref',None)],
  f1ax='Carbohidratos de la bebida usados, g por minuto',
  f1c=f'Fuentes: {L["r25"]} y {L["r26"]}, ensayos de laboratorio, cada corredor probó las tres dosis. Sin prueba de rendimiento. Los síntomas digestivos fueron máximos con 120 g/h en ambos. Science in Sport financió el estudio de 2025; su sitio dice que hizo el de 2026 (declaraciones no vistas).',
  tabh1=['Grupo y dosis','Nota','Carbohidratos usados'],
  f2t='Más carbohidratos sostuvieron mejor la potencia', f2s='Potencia crítica (vatios) en fresco y después de 3 horas de pedaleo. 16 ciclistas y triatletas entrenados',
  f2r=[('En fresco','antes del pedaleo',277,'277 W','ref',None),('Agua','después de 3 h',236,'236 W','ref',None),('60 g/h','después de 3 h',257,'257 W','ref',None),('120 g/h','después de 3 h',266,'266 W','pc',None)],
  f2ax='Potencia crítica, vatios',
  f2c=f'Fuente: {L["norte"]}, ensayo cruzado aleatorizado, 15 hombres y 1 mujer, pedaleo en laboratorio tras una carga de carbohidratos. No midió tiempo en carrera.',
  tabh2=['Condición','Nota','Potencia crítica'],
  f3t='Lo que 120 g/h mostró y lo que no', f3s='Tres números para pensar antes de subir tu consumo',
  f3cards=[('30 g/h','aprox. lo que quedó sin usar con 120 g/h en un estudio','revisión de expertos, eficiencia de cerca de 76%','res'),
           ('Máximos','síntomas digestivos con 120 g/h en los dos estudios con maratonistas','8 hombres de élite, 8 mujeres muy entrenadas y de élite',''),
           ('155.9%','subida de un marcador de daño muscular con 120 g/h, frente a 963.4% con 90','el tiempo de carrera no cambió','')],
  f3c=f'Fuentes: {L["plews"]} (opinión de expertos), {L["r25"]} y {L["r26"]} (ensayos de laboratorio), {L["viribay"]} (ensayo en carrera, 6 o 7 hombres de élite por grupo).',
  tabh3=['Número','Hallazgo','Detalle'],
 )}

def cards(t, key, extra=''):
    return f'<div class="rp-cards{extra}" aria-hidden="true">' + ''.join(f'<div class="rp-card{" rp-res" if k else ""}"><b>{n}</b><span>{d}</span>{f"<small>{s}</small>" if s else ""}</div>' for n, d, s, k in t[key]) + '</div>'

def barfig(t, n, lo, hi, ticks, fmt):
    body = bars(t[f'f{n}r'], lo, hi, ticks, fmt)
    return f'<figure class="rp-fig" aria-label="{html.escape(t[f"f{n}t"])}"><h4>{t[f"f{n}t"]}</h4><p class="rp-sub">{t[f"f{n}s"]}</p><div aria-hidden="true">{body}<p class="rp-axl">{t[f"f{n}ax"]}</p></div>' + \
      table(t[f'f{n}s'], t[f'tabh{n}'], [(a, b, l) for a, b, v, l, k, w in t[f'f{n}r']]) + f'<figcaption>{t[f"f{n}c"]}</figcaption></figure>'

def fig1(t): return barfig(t, 1, 0, 2.5, [0, 0.5, 1.0, 1.5, 2.0, 2.5], lambda x: f'{x:.1f}')
def fig2(t): return barfig(t, 2, 0, 300, [0, 100, 200, 300], lambda x: f'{x}')
def fig3(t):
    return f'<figure class="rp-fig" aria-label="{html.escape(t["f3t"])}"><h4>{t["f3t"]}</h4><p class="rp-sub">{t["f3s"]}</p>{cards(t,"f3cards"," rp-c3")}' + \
      table(t['f3s'], t['tabh3'], [(n, html.unescape(d), html.unescape(s)) for n, d, s, k in t['f3cards']]) + f'<figcaption>{t["f3c"]}</figcaption></figure>'

FIGS = [('fig1-oxidation', fig1), ('fig2-critical-power', fig2), ('fig3-tradeoff', fig3)]
out = {}
for Lg in ('en', 'es'):
    for name, fn in FIGS:
        snip = fn(T[Lg])
        open(f'{name}-{Lg}.html', 'w').write(CSS + '\n' + snip + '\n')
        out[(name, Lg)] = snip
prev = '<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Blog 12 figures</title><link rel="stylesheet" href="../../../../assets/fonts/fonts.css">' + CSS + \
 '<style>body{margin:0;background:#F4F2ED;font-family:Inter,sans-serif}main{max-width:720px;margin:0 auto;padding:24px 16px}h2{font-family:"Inter Display",Inter;margin:40px 0 0}</style></head><body><main>'
for Lg in ('en', 'es'):
    prev += f'<h2>{Lg.upper()}</h2>' + ''.join(out[(n, Lg)] for n, _ in FIGS)
open('preview.html', 'w').write(prev + '</main></body></html>')
print('ok')
