# Builds self-contained HTML figure snippets (EN/ES) for blog 08, plus a preview page.
# Same structure and class names as blogs 01 to 07; Hydration pillar color #2E9FD8.
import html
PC, PC2 = '#2E9FD8', '#E3F2FA'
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
.rp-fig .rp-card b{color:#1B6F99}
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
 'almond': '<a href="https://doi.org/10.1056/NEJMoa043901">Almond et al. 2005</a>',
 'beis': '<a href="https://doi.org/10.1097/JSM.0b013e31824a55d7">Beis et al. 2012</a>',
 'goulet': '<a href="https://doi.org/10.1136/bjsm.2010.077966">Goulet 2011</a>',
 'sawka': '<a href="https://doi.org/10.1249/mss.0b013e31802ca597">Sawka et al. 2007</a>',
 'hoffman': '<a href="https://doi.org/10.1249/MSS.0000000000000599">Hoffman &amp; Stuempfle 2015</a>',
}
T = {
 'en': dict(
  f1t='Boston 2002: who finished with low blood sodium', f1s='488 runners gave a usable blood sample at the finish',
  f1cards=[('13%','had low blood sodium (135 mmol/L or less)','','res'),('0.6%','had critically low sodium (120 mmol/L or less)','',''),
           ('4.2','odds ratio for gaining weight during the race','95% CI 2.2 to 8.2',''),('7.4','odds ratio for finishing over 4:00 vs under 3:30','95% CI 2.9 to 23.1','')],
  f1c=f'Source: {L["almond"]}. Cohort study, one race, volunteers. Observational, so these are links, not proof. Drinking more than 3 L (about 101 oz) and drinking every mile were also linked.',
  tabh1=['Number','Finding','Detail'],
  f2t='How much body weight they lost', f2s='Percent of body weight. The dark line is the 2% loss that the ACSM 2007 stand aims to stay under.',
  f2r=[('Elite marathon winners','10 men, 13 races, estimated',8.8,'8.8%','pc',(6.6,11.7)),
       ('2009 Dubai winner','measured',9.8,'9.8%','pc',None),
       ('Cyclists in time trials','5 studies, 39 people. Power: no change',2.20,'2.20%','ref',None)],
  f2ax='Percent of body weight lost',
  f2c=f'Sources: {L["beis"]} (range 6.6 to 11.7% shown by the line on the bar; about 0.55 L, or 19 oz, drunk an hour); {L["goulet"]} (power +0.06%, p = 0.94); {L["sawka"]}. Elite data are estimates from 10 men running about 2 h 6 min. Don\'t copy them.',
  tabh2=['Group','Detail','Body weight lost'],
  f3t='Western States 100: the authors point to overdrinking, not too little salt', f3s='Finishers of the 161 km (100 mile) race',
  f3cards=[('6.6%','of finishers had low blood sodium','','res'),('93.9%','of finishers used sodium supplements','',''),
           ('4.3%','None with low sodium had lost more than this share of body weight','','')],
  f3c=f'Source: {L["hoffman"]}. Observational, one race, self-reported intake; about half the finishers gave full data.',
  tabh3=['Number','Finding','Detail'],
 ),
 'es': dict(
  f1t='Boston 2002: quién terminó con el sodio bajo', f1s='488 corredores dieron una muestra de sangre útil en la meta',
  f1cards=[('13%','tenía el sodio bajo (135 mmol/L o menos)','','res'),('0.6%','tenía el sodio en nivel crítico (120 mmol/L o menos)','',''),
           ('4.2','razón de momios por subir de peso durante la carrera','IC 95% de 2.2 a 8.2',''),('7.4','razón de momios por terminar en más de 4:00 frente a menos de 3:30','IC 95% de 2.9 a 23.1','')],
  f1c=f'Fuente: {L["almond"]}. Estudio de cohorte, una sola carrera, voluntarios. Es observacional: son relaciones, no pruebas. Tomar más de 3 L (unas 101 oz) y tomar en cada milla también se relacionaron.',
  tabh1=['Número','Hallazgo','Detalle'],
  f2t='Cuánto peso perdieron', f2s='Porcentaje del peso corporal. La línea oscura es el 2% que la postura del ACSM de 2007 busca no superar.',
  f2r=[('Ganadores de maratones de élite','10 hombres, 13 carreras, estimado',8.8,'8.8%','pc',(6.6,11.7)),
       ('Ganador de Dubái 2009','medido',9.8,'9.8%','pc',None),
       ('Ciclistas en contrarreloj','5 estudios, 39 personas. Potencia: sin cambio',2.20,'2.20%','ref',None)],
  f2ax='Porcentaje del peso corporal perdido',
  f2c=f'Fuentes: {L["beis"]} (rango de 6.6 a 11.7%, marcado con la línea sobre la barra; unos 0.55 L, o 19 oz, tomados por hora); {L["goulet"]} (potencia +0.06%, p = 0.94); {L["sawka"]}. Los datos de élite son estimaciones de 10 hombres que corren en unas 2 h 6 min. No los copies.',
  tabh2=['Grupo','Detalle','Peso perdido'],
  f3t='Western States 100: los autores lo atribuyen a tomar de más, no a la falta de sal', f3s='Quienes terminaron la carrera de 161 km (100 millas)',
  f3cards=[('6.6%','de quienes terminaron tenía el sodio bajo','','res'),('93.9%','de quienes terminaron usó suplementos de sodio','',''),
           ('4.3%','Ninguno con el sodio bajo había perdido más de esta parte de su peso','','')],
  f3c=f'Fuente: {L["hoffman"]}. Observacional, una sola carrera, consumo reportado por los corredores; cerca de la mitad de quienes terminaron dio datos completos.',
  tabh3=['Número','Hallazgo','Detalle'],
 )}

def cards(t, key, extra=''):
    return f'<div class="rp-cards{extra}" aria-hidden="true">' + ''.join(f'<div class="rp-card{" rp-res" if k else ""}"><b>{n}</b><span>{d}</span>{f"<small>{s}</small>" if s else ""}</div>' for n, d, s, k in t[key]) + '</div>'

def fig1(t):
    return f'<figure class="rp-fig" aria-label="{html.escape(t["f1t"])}"><h4>{t["f1t"]}</h4><p class="rp-sub">{t["f1s"]}</p>{cards(t,"f1cards")}' + \
      table(t['f1s'], t['tabh1'], [(n, d, s) for n, d, s, k in t['f1cards']]) + f'<figcaption>{t["f1c"]}</figcaption></figure>'

def fig2(t):
    body = bars(t['f2r'], 0, 12, [0, 2, 4, 6, 8, 10, 12], lambda x: f'{x}%' if x in (0, 2, 4, 8, 12) else '', refline=2)
    return f'<figure class="rp-fig" aria-label="{html.escape(t["f2t"])}"><h4>{t["f2t"]}</h4><p class="rp-sub">{t["f2s"]}</p>{body}<p class="rp-axl">{t["f2ax"]}</p>' + \
      table(t['f2s'], t['tabh2'], [(a, b, l) for a, b, v, l, k, w in t['f2r']]) + f'<figcaption>{t["f2c"]}</figcaption></figure>'

def fig3(t):
    return f'<figure class="rp-fig" aria-label="{html.escape(t["f3t"])}"><h4>{t["f3t"]}</h4><p class="rp-sub">{t["f3s"]}</p>{cards(t,"f3cards"," rp-c3")}' + \
      table(t['f3s'], t['tabh3'], [(n, d, s) for n, d, s, k in t['f3cards']]) + f'<figcaption>{t["f3c"]}</figcaption></figure>'

FIGS = [('fig1-boston-risk', fig1), ('fig2-weight-loss', fig2), ('fig3-western-states', fig3)]
out = {}
for Lg in ('en', 'es'):
    for name, fn in FIGS:
        snip = fn(T[Lg])
        open(f'{name}-{Lg}.html', 'w').write(CSS + '\n' + snip + '\n')
        out[(name, Lg)] = snip
prev = '<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Blog 08 figures</title><link rel="stylesheet" href="../../../../assets/fonts/fonts.css">' + CSS + \
 '<style>body{margin:0;background:#F4F2ED;font-family:Inter,sans-serif}main{max-width:720px;margin:0 auto;padding:24px 16px}h2{font-family:"Inter Display",Inter;margin:40px 0 0}</style></head><body><main>'
for Lg in ('en', 'es'):
    prev += f'<h2>{Lg.upper()}</h2>' + ''.join(out[(n, Lg)] for n, _ in FIGS)
open('preview.html', 'w').write(prev + '</main></body></html>')
print('ok')
