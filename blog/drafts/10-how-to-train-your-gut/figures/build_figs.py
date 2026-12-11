# Builds self-contained HTML figure snippets (EN/ES) for blog 10, plus a preview page.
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
 'miall': '<a href="https://doi.org/10.1111/sms.12912">Miall et al. 2018</a>',
 'costa': '<a href="https://doi.org/10.1139/apnm-2016-0453">Costa et al. 2017</a>',
 'martinez': '<a href="https://doi.org/10.1123/ijsnem.2024-0145">Martinez et al. 2025</a>',
 'mauvieux': '<a href="https://doi.org/10.3390/nu18071033">Mauvieux et al. 2026</a>',
 'stuempfle': '<a href="https://doi.org/10.1080/02640414.2015.1012104">Stuempfle &amp; Hoffman 2015</a>',
 'mougin': '<a href="https://www.sciencedirect.com/science/article/pii/S1440244026002318">Mougin et al. 2026</a>',
}
T = {
 'en': dict(
  f1t='Less unabsorbed carbs after 2 weeks of practice', f1s='Peak breath hydrogen (ppm), a sign carbs were not absorbed, before and after 2 weeks of daily 1-hour runs. 18 runners',
  f1r=[('Carbs, 90 g/h','before',13,'13 ppm','ref',None),('Carbs, 90 g/h','after 2 weeks',6,'6 ppm','pc',None),
       ('Placebo','before',11,'11 ppm','ref',None),('Placebo','after 2 weeks',10,'10 ppm','ref',None)],
  f1ax='Peak breath hydrogen (ppm), lower is better',
  f1c=f'Source: {L["miall"]}, blinded randomized trial, read from the abstract. Small sample, lab, 3 hours, not a race.',
  tabh1=['Group','When','Peak breath hydrogen'],
  f2t='Gut symptoms fell with practice', f2s='Drop in gut symptoms after training the gut, in two lab trials',
  f2r=[('Carb food','2 weeks, Costa',63,'63%','pc',None),('Carb gel-discs','2 weeks, Costa',60,'60%','pc',None),
       ('Carb supplement','7 days, Martinez',38,'38%','pc',None),('Fat supplement','7 days, Martinez',27,'27%','ref',None)],
  f2ax='Percent drop in gut symptoms',
  f2c=f'Sources: {L["costa"]} (25 runners, symptoms during a 2-hour run) and {L["martinez"]} (44 athletes, total symptom severity at 87 g/h). Randomized trials, read from the abstracts. The studies measured symptoms in different ways, so compare within a study, not across.',
  tabh2=['Practice with','Length and study','Drop in symptoms'],
  f3t='Why the gut matters on race day', f3s='Numbers from three self-reported surveys',
  f3cards=[('7.04','adjusted odds ratio of dropping out with gut symptoms in a race','497 athletes, Mauvieux et al. 2026','res'),
           ('35.6%','of Western States 100 dropouts named gut symptoms as one reason','272 runners, Stuempfle &amp; Hoffman 2015',''),
           ('100% vs 69%','had a structured carb plan: finishers under 18 h vs 24 to 30 h','Western States 2025, Mougin et al. 2026','')],
  f3c=f'Sources: {L["mauvieux"]}, {L["stuempfle"]}, {L["mougin"]}. Surveys, so links, not proof.',
  tabh3=['Number','Finding','Detail'],
 ),
 'es': dict(
  f1t='Menos carbohidratos sin absorber tras 2 semanas de práctica', f1s='Pico de hidrógeno en el aliento (ppm), señal de carbohidratos no absorbidos, antes y después de 2 semanas de carreras diarias de 1 hora. 18 corredores',
  f1r=[('Carbohidratos, 90 g/h','antes',13,'13 ppm','ref',None),('Carbohidratos, 90 g/h','tras 2 semanas',6,'6 ppm','pc',None),
       ('Placebo','antes',11,'11 ppm','ref',None),('Placebo','tras 2 semanas',10,'10 ppm','ref',None)],
  f1ax='Pico de hidrógeno en el aliento (ppm), menos es mejor',
  f1c=f'Fuente: {L["miall"]}, ensayo aleatorizado a ciegas, leído del resumen. Muestra pequeña, laboratorio, 3 horas, no una carrera.',
  tabh1=['Grupo','Momento','Pico de hidrógeno'],
  f2t='Los síntomas digestivos bajaron con la práctica', f2s='Caída de los síntomas después de entrenar el estómago, en dos ensayos de laboratorio',
  f2r=[('Comida con carbohidratos','2 semanas, Costa',63,'63%','pc',None),('Gel-discos de carbohidratos','2 semanas, Costa',60,'60%','pc',None),
       ('Suplemento de carbohidratos','7 días, Martinez',38,'38%','pc',None),('Suplemento de grasa','7 días, Martinez',27,'27%','ref',None)],
  f2ax='Porcentaje de caída de los síntomas',
  f2c=f'Fuentes: {L["costa"]} (25 corredores, síntomas en una carrera de 2 horas) y {L["martinez"]} (44 atletas, intensidad total de los síntomas a 87 g/h). Ensayos aleatorizados, leídos de los resúmenes. Midieron los síntomas de distinta forma: compara dentro de cada estudio, no entre estudios.',
  tabh2=['Práctica con','Duración y estudio','Caída de los síntomas'],
  f3t='Por qué el estómago importa el día de la carrera', f3s='Cifras de tres encuestas autorreportadas',
  f3cards=[('7.04','odds ratio ajustado de abandonar con síntomas digestivos en carrera','497 atletas, Mauvieux et al. 2026','res'),
           ('35.6%','de los que abandonaron la Western States 100 señaló el estómago como una razón','272 corredores, Stuempfle &amp; Hoffman 2015',''),
           ('100% vs 69%','tenía un plan de carbohidratos: llegadas en menos de 18 h vs 24 a 30 h','Western States 2025, Mougin et al. 2026','')],
  f3c=f'Fuentes: {L["mauvieux"]}, {L["stuempfle"]}, {L["mougin"]}. Encuestas: relaciones, no pruebas.',
  tabh3=['Número','Hallazgo','Detalle'],
 )}

def cards(t, key, extra=''):
    return f'<div class="rp-cards{extra}" aria-hidden="true">' + ''.join(f'<div class="rp-card{" rp-res" if k else ""}"><b>{n}</b><span>{d}</span>{f"<small>{s}</small>" if s else ""}</div>' for n, d, s, k in t[key]) + '</div>'

def barfig(t, n, lo, hi, ticks, fmt):
    body = bars(t[f'f{n}r'], lo, hi, ticks, fmt)
    return f'<figure class="rp-fig" aria-label="{html.escape(t[f"f{n}t"])}"><h4>{t[f"f{n}t"]}</h4><p class="rp-sub">{t[f"f{n}s"]}</p><div aria-hidden="true">{body}<p class="rp-axl">{t[f"f{n}ax"]}</p></div>' + \
      table(t[f'f{n}s'], t[f'tabh{n}'], [(a, b, l) for a, b, v, l, k, w in t[f'f{n}r']]) + f'<figcaption>{t[f"f{n}c"]}</figcaption></figure>'

def fig1(t): return barfig(t, 1, 0, 14, [0, 2, 4, 6, 8, 10, 12, 14], lambda x: str(x) if x % 4 == 0 else '')
def fig2(t): return barfig(t, 2, 0, 70, [0, 10, 20, 30, 40, 50, 60, 70], lambda x: f'{x}%' if x % 20 == 0 else '')
def fig3(t):
    return f'<figure class="rp-fig" aria-label="{html.escape(t["f3t"])}"><h4>{t["f3t"]}</h4><p class="rp-sub">{t["f3s"]}</p>{cards(t,"f3cards"," rp-c3")}' + \
      table(t['f3s'], t['tabh3'], [(n, html.unescape(d), html.unescape(s)) for n, d, s, k in t['f3cards']]) + f'<figcaption>{t["f3c"]}</figcaption></figure>'

FIGS = [('fig1-hydrogen', fig1), ('fig2-symptoms', fig2), ('fig3-race-day', fig3)]
out = {}
for Lg in ('en', 'es'):
    for name, fn in FIGS:
        snip = fn(T[Lg])
        open(f'{name}-{Lg}.html', 'w').write(CSS + '\n' + snip + '\n')
        out[(name, Lg)] = snip
prev = '<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Blog 10 figures</title><link rel="stylesheet" href="../../../../assets/fonts/fonts.css">' + CSS + \
 '<style>body{margin:0;background:#F4F2ED;font-family:Inter,sans-serif}main{max-width:720px;margin:0 auto;padding:24px 16px}h2{font-family:"Inter Display",Inter;margin:40px 0 0}</style></head><body><main>'
for Lg in ('en', 'es'):
    prev += f'<h2>{Lg.upper()}</h2>' + ''.join(out[(n, Lg)] for n, _ in FIGS)
open('preview.html', 'w').write(prev + '</main></body></html>')
print('ok')
