# Builds self-contained HTML figure snippets (EN/ES) for blog 11, plus a preview page.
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
 'stuempfle': '<a href="https://doi.org/10.1080/02640414.2015.1012104">Stuempfle &amp; Hoffman 2015</a>',
 'mauvieux': '<a href="https://doi.org/10.3390/nu18071033">Mauvieux et al. 2026</a>',
 'podlogar': '<a href="https://doi.org/10.1113/JP289304">Podlogar et al. 2026</a>',
}
T = {
 'en': dict(
  f1t='Almost every runner had a gut symptom, mostly mild', f1s='Share of 272 Western States 100 runners reporting each symptom at any severity',
  f1r=[('Any gut symptom','at least one of 12',96.0,'96.0%','pc',None),('Flatulence','',65.9,'65.9%','ref',None),
       ('Belching','',61.3,'61.3%','ref',None),('Nausea','',60.3,'60.3%','pc',None)],
  f1ax='Percent of runners. Average severity was about 1 on a scale of 0 to 4',
  f1c=f'Source: {L["stuempfle"]}, post-race survey, one race, self-reported. Counts any symptom at any severity, so it is not the share with serious problems.',
  tabh1=['Symptom','Note','Share of runners'],
  f2t='Nausea is the one that ends races', f2s='What runners said about gut symptoms and their race',
  f2cards=[('35.6%','of runners who dropped out named gut symptoms as one reason','90.5% of them named nausea','res'),
           ('43.9%','of finishers said gut symptoms hurt their performance','86.0% of them named nausea',''),
           ('7.04','adjusted odds ratio of dropping out with gut symptoms in a race','497 athletes, several sports','')],
  f2c=f'Sources: {L["stuempfle"]} (Western States 100, 272 runners) and {L["mauvieux"]} (497 endurance and ultra-endurance athletes). Self-reported surveys, so links, not proof.',
  tabh2=['Number','Finding','Detail'],
  f3t='In the heat, the body used less of the glucose drunk', f3s='Use of drunk glucose (g per minute) during 90 minutes of easy cycling at 90 g/h. 17 endurance-trained adults',
  f3r=[('20°C (68°F)','',0.51,'0.51 g/min','ref',(0.45,0.57)),('40°C (104°F)','about 27% less',0.37,'0.37 g/min','pc',(0.31,0.43)),
       ('40°C (104°F)','after 9 days of heat acclimation',0.38,'0.38 g/min','pc',(0.31,0.44))],
  f3ax='Drunk glucose used, g per minute (lines show 95% confidence limits)',
  f3c=f'Source: {L["podlogar"]}, controlled lab trial, read from the abstract. Glucose only, cycling at a low intensity, dry heat. A university news release ties the senior author to a commercial carb test (fuelsync).',
  tabh3=['Condition','Note','Glucose used'],
 ),
 'es': dict(
  f1t='Casi todos tuvieron algún síntoma, casi siempre leve', f1s='Porcentaje de 272 corredores de la Western States 100 que reportó cada síntoma, de cualquier intensidad',
  f1r=[('Algún síntoma digestivo','al menos uno de 12',96.0,'96.0%','pc',None),('Gases','',65.9,'65.9%','ref',None),
       ('Eructos','',61.3,'61.3%','ref',None),('Náuseas','',60.3,'60.3%','pc',None)],
  f1ax='Porcentaje de corredores. La intensidad promedio fue de alrededor de 1 en una escala de 0 a 4',
  f1c=f'Fuente: {L["stuempfle"]}, encuesta después de la carrera, una sola carrera, autorreportada. Cuenta cualquier síntoma de cualquier intensidad, así que no es el porcentaje con problemas serios.',
  tabh1=['Síntoma','Nota','Porcentaje de corredores'],
  f2t='Las náuseas son las que te sacan de la carrera', f2s='Lo que dijeron los corredores sobre el estómago y su carrera',
  f2cards=[('35.6%','de los que abandonaron señaló el estómago como una razón','el 90.5% de ellos mencionó náuseas','res'),
           ('43.9%','de los que terminaron dijo que el estómago afectó su rendimiento','el 86.0% de ellos mencionó náuseas',''),
           ('7.04','odds ratio ajustado de abandonar con síntomas digestivos en carrera','497 atletas, varios deportes','')],
  f2c=f'Fuentes: {L["stuempfle"]} (Western States 100, 272 corredores) y {L["mauvieux"]} (497 atletas de resistencia y ultrarresistencia). Encuestas autorreportadas: relaciones, no pruebas.',
  tabh2=['Número','Hallazgo','Detalle'],
  f3t='Con calor, el cuerpo aprovechó menos la glucosa bebida', f3s='Uso de la glucosa bebida (g por minuto) en 90 minutos de pedaleo suave a 90 g/h. 17 adultos entrenados en resistencia',
  f3r=[('20°C (68°F)','',0.51,'0.51 g/min','ref',(0.45,0.57)),('40°C (104°F)','cerca de 27% menos',0.37,'0.37 g/min','pc',(0.31,0.43)),
       ('40°C (104°F)','tras 9 días de aclimatación al calor',0.38,'0.38 g/min','pc',(0.31,0.44))],
  f3ax='Glucosa bebida usada, g por minuto (las líneas muestran los límites de confianza del 95%)',
  f3c=f'Fuente: {L["podlogar"]}, ensayo controlado de laboratorio, leído del resumen. Solo glucosa, pedaleo a baja intensidad, calor seco. Un comunicado de la universidad vincula al autor principal con una prueba comercial de carbohidratos (fuelsync).',
  tabh3=['Condición','Nota','Glucosa usada'],
 )}

def cards(t, key, extra=''):
    return f'<div class="rp-cards{extra}" aria-hidden="true">' + ''.join(f'<div class="rp-card{" rp-res" if k else ""}"><b>{n}</b><span>{d}</span>{f"<small>{s}</small>" if s else ""}</div>' for n, d, s, k in t[key]) + '</div>'

def barfig(t, n, lo, hi, ticks, fmt):
    body = bars(t[f'f{n}r'], lo, hi, ticks, fmt)
    return f'<figure class="rp-fig" aria-label="{html.escape(t[f"f{n}t"])}"><h4>{t[f"f{n}t"]}</h4><p class="rp-sub">{t[f"f{n}s"]}</p><div aria-hidden="true">{body}<p class="rp-axl">{t[f"f{n}ax"]}</p></div>' + \
      table(t[f'f{n}s'], t[f'tabh{n}'], [(a, b, l) for a, b, v, l, k, w in t[f'f{n}r']]) + f'<figcaption>{t[f"f{n}c"]}</figcaption></figure>'

def fig1(t): return barfig(t, 1, 0, 100, [0, 25, 50, 75, 100], lambda x: f'{x}%' if x % 50 == 0 else '')
def fig2(t):
    return f'<figure class="rp-fig" aria-label="{html.escape(t["f2t"])}"><h4>{t["f2t"]}</h4><p class="rp-sub">{t["f2s"]}</p>{cards(t,"f2cards"," rp-c3")}' + \
      table(t['f2s'], t['tabh2'], [(n, html.unescape(d), html.unescape(s)) for n, d, s, k in t['f2cards']]) + f'<figcaption>{t["f2c"]}</figcaption></figure>'
def fig3(t): return barfig(t, 3, 0, 0.6, [0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6], lambda x: f'{x:.1f}' if round(x*10) % 2 == 0 else '')

FIGS = [('fig1-symptoms', fig1), ('fig2-race-enders', fig2), ('fig3-heat-glucose', fig3)]
out = {}
for Lg in ('en', 'es'):
    for name, fn in FIGS:
        snip = fn(T[Lg])
        open(f'{name}-{Lg}.html', 'w').write(CSS + '\n' + snip + '\n')
        out[(name, Lg)] = snip
prev = '<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Blog 11 figures</title><link rel="stylesheet" href="../../../../assets/fonts/fonts.css">' + CSS + \
 '<style>body{margin:0;background:#F4F2ED;font-family:Inter,sans-serif}main{max-width:720px;margin:0 auto;padding:24px 16px}h2{font-family:"Inter Display",Inter;margin:40px 0 0}</style></head><body><main>'
for Lg in ('en', 'es'):
    prev += f'<h2>{Lg.upper()}</h2>' + ''.join(out[(n, Lg)] for n, _ in FIGS)
open('preview.html', 'w').write(prev + '</main></body></html>')
print('ok')
