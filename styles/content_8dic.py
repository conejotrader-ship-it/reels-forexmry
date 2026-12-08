import json
CTA=["Robot Trust Gold Mr. Y. Link en bio.","Robot Trust Gold, Míster Y. Link en bio."]
def s(*x): return [[v,v] for v in x]
L=[
{"name":"ZoomEquivocada","page":"v373_comic_zoom_equivocada_2020","style":"comic","acc":"#ffe11f","bpm":118,"prog":[[40,"m"],[43,"M"],[45,"m"],[47,"m"]],
"hook":["SUBIÓ 7 VECES","LA ZOOM","EQUIVOCADA"],
"blocks":[{"h":"2020: TODOS EN VIDEOLLAMADA","big":"ZOOM","sub":"muchos corrieron a comprar la acción","cards":["La app famosa: Zoom Video","Su símbolo en bolsa: ZM","Había otro símbolo: ZOOM"]},
{"h":"OTRA EMPRESA","big":"≈ 3 → 20+","sub":"dólares por acción, en cerca de un mes","cards":["Zoom Technologies","Nada que ver con videollamadas","El nombre confundió a compradores"]},
{"h":"26 DE MARZO DE 2020","big":"FRENADA","sub":"la SEC suspendió la acción","cards":["Sin informes públicos desde 2015","Motivo: la confusión de nombres","Fuentes: Fortune; The Next Web"]}],
"lesson":["VERIFICA","EL SÍMBOLO"],
"subs":s("Subió 7 veces la Zoom equivocada.","En 2020, con todos en videollamadas, muchos corrieron a comprar acciones de Zoom.","Pero otra empresa tenía el símbolo ZOOM. Pasó de unos 3 a más de 20 dólares.","La SEC la suspendió. No publicaba cuentas desde 2015. La buena era ZM.","Para tu robot: verifica el símbolo exacto.")+[CTA]},
{"name":"OroToronto","page":"v374_tiza_robo_oro_toronto_2023","style":"tiza","acc":"#ffe58a","bpm":100,"prog":[[38,"m"],[41,"M"],[36,"M"],[43,"M"]],
"hook":["400 KILOS DE ORO","CON UN PAPEL","FALSO"],
"blocks":[{"h":"AEROPUERTO DE TORONTO","big":"6.600","sub":"lingotes llegados desde Suiza","cards":["17 de abril de 2023","Más de 400 kilos de oro","Carga de un vuelo de Air Canada"]},
{"h":"EL TRUCO","big":"1 PAPEL","sub":"una guía de carga alterada","cards":["Era de un envío de mariscos","Un montacargas sacó el oro","Se fue en un camión"]},
{"h":"EL BOTÍN","big":"+20 M","sub":"de dólares canadienses en oro","cards":["Un implicado se declaró culpable","Condena: 4 años","Fuentes: Policía de Peel; Global News"]}],
"lesson":["PROTEGE","TUS CLAVES"],
"subs":s("400 kilos de oro con un papel falso.","Abril de 2023, aeropuerto de Toronto. Desde Suiza llegan 6.600 lingotes.","Un camión presenta una guía alterada, de un envío de mariscos. Un montacargas le sube el oro.","Valía más de 20 millones de dólares canadienses. Un implicado ya se declaró culpable.","Para tu robot: protege tus claves.")+[CTA]},
{"name":"ChinaOro","page":"v375_neon_china_oro_nov2026","style":"neon","acc":"#ffd23f","bpm":112,"prog":[[40,"m"],[36,"M"],[43,"M"],[38,"M"]],
"hook":["SU ORO CAYÓ","US$ 18.000 M","Y COMPRÓ MÁS"],
"blocks":[{"h":"BANCO CENTRAL DE CHINA","big":"640.000","sub":"onzas compradas en noviembre","cards":["Casi 20 toneladas","Dato oficial del 7 de diciembre","En octubre: 830.000 onzas"]},
{"h":"SIN PARAR","big":"25","sub":"meses seguidos comprando","cards":["78,94 millones de onzas","Unas 2.455 toneladas","Compra desde noviembre de 2024"]},
{"h":"VALOR DE SU ORO","big":"−18.000 M","sub":"dólares menos que en octubre","cards":["Octubre: US$ 306.400 millones","Noviembre: US$ 288.400 millones","Fuentes: SAFE; SEE News"]}],
"lesson":["TU PLAZO","NO ES EL SUYO"],
"subs":s("El oro de China cayó. Y compró más.","En noviembre sumó 640.000 onzas, casi 20 toneladas. Es dato oficial.","Van 25 meses seguidos comprando. Ya acumula unas 2.400 toneladas.","Aun así, su oro valía 18.000 millones de dólares menos que en octubre.","Para tu robot: tu plazo no es el suyo.")+[CTA]},
]
json.dump(L,open('content_cortos_8dic.json','w'),ensure_ascii=False,indent=1)
