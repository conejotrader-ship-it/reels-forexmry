import json
FIN=["Robot Trust Gold Mr. Y. Link en bio.","Robot Trust Gold, Míster Y. Link en bio."]
def S(v,s=None): return [v, s or v]
R=[
dict(name="SSCentralAmerica1857",page="v424_tiza_ss_central_america_1857",style="tiza",acc="#ffe58a",bpm=106,
 prog=[[38,"m"],[34,"M"],[41,"M"],[38,"m"]],
 hook=["≈ 15 TONELADAS","DE ORO","SE HUNDIERON"],
 blocks=[
  dict(h="12 DE SEPTIEMBRE DE 1857",big="≈ 15 t",sub="de oro, según National Geographic",cards=["Un vapor volvía con oro de California","Se hundió en una tormenta","Fuente: National Geographic, Smithsonian"]),
  dict(h="EL PÁNICO DE 1857",big="UN GOLPE",sub="contribuyó a una crisis financiera",cards=["Murieron más de 400 personas","Fue una causa más, no la única","Fuente: National Geographic, CBS News"]),
  dict(h="EL HALLAZGO",big="≈ 1988",sub="lo encontraron cazadores de tesoros",cards=["Las fuentes dan 1987 o 1988","Se han rescatado monedas y lingotes","Fuente: Smithsonian, CBS News"])],
 lesson=["MIRA MÁS DE","UNA SEÑAL"],
 subs=[S("Quince toneladas de oro, al fondo del mar."),
  S("En 1857 un vapor con oro se hundió. Murieron más de 400 personas.","En mil ochocientos cincuenta y siete, un vapor con oro se hundió. Murieron más de cuatrocientas personas."),
  S("Aquella pérdida contribuyó al pánico financiero de 1857. No fue la única causa.","Aquella pérdida contribuyó al pánico financiero de ese año. No fue la única causa."),
  S("Su naufragio se halló hacia 1988 y aún se rescatan monedas y lingotes.","Su naufragio se halló hacia mil novecientos ochenta y ocho, y aún se rescatan monedas y lingotes."),
  S("Para tu robot: mira más de una señal."),FIN]),
dict(name="OroCae35Pct",page="v425_teletipo_oro_24dic2026",style="teletipo",acc="#ffb52e",bpm=118,
 prog=[[40,"m"],[36,"M"],[43,"M"],[38,"m"]],
 hook=["EL ORO","≈ −35 %","DESDE SU RÉCORD"],
 blocks=[
  dict(h="24 DE DICIEMBRE DE 2026",big="≈ US$ 3.640",sub="la onza, en operaciones del día",cards=["Rumbo a su 3.ª caída semanal seguida","Récord de enero: ≈ US$ 5.595","Fuente: Reuters vía Kitco y The Star"]),
  dict(h="EN EL AÑO",big="≈ −15 %",sub="rumbo a su peor año desde 2013",cards=["Aún no es un cierre anual","Desde el récord: ≈ −35 %","Fuente: Reuters vía Kitco"]),
  dict(h="LO QUE VIENE (EXPECTATIVA)",big="≈ 85 %",sub="de otra alza de la Fed en enero",cards=["Según CME FedWatch; no es decisión","Esas apuestas pesan sobre el oro","Fuente: Reuters vía Kitco y The Star"])],
 lesson=["CUIDADO EN","DÍAS FESTIVOS"],
 subs=[S("El oro cae más de un tercio desde su récord."),
  S("El 24 de diciembre rondó los US$ 3.640 y va por su tercera semana a la baja.","El veinticuatro de diciembre rondó los tres mil seiscientos cuarenta dólares y va por su tercera semana a la baja."),
  S("En el año pierde ≈ 15 %: sería su peor año desde 2013.","En el año pierde cerca de quince por ciento: sería su peor año desde dos mil trece."),
  S("El mercado ve ≈ 85 % de otra alza de la Fed en enero. Es expectativa, no decisión.","El mercado ve cerca de ochenta y cinco por ciento de otra alza de la Fed en enero. Es expectativa, no decisión."),
  S("Para tu robot: cuidado en días festivos."),FIN]),
dict(name="Volkswagen2008",page="v426_neon_volkswagen_2008",style="neon",acc="#ffd23f",bpm=122,
 prog=[[36,"M"],[41,"M"],[38,"m"],[43,"M"]],
 hook=["VOLKSWAGEN FUE","LA MÁS VALIOSA","DEL MUNDO"],
 blocks=[
  dict(h="28 DE OCTUBRE DE 2008",big="> 4 VECES",sub="subió su acción en solo dos días",cards=["Superó los € 1.000 por acción","Pasó por un momento a Exxon","Fuente: Bloomberg, IMD"]),
  dict(h="EL VALOR EN SU MÁXIMO",big="≈ US$ 370.000 M",sub="valió ese día, según Bloomberg",cards=["Exxon: ≈ US$ 343.000 M el día antes","Duró solo un momento","Fuente: Bloomberg, CNNMoney"]),
  dict(h="¿POR QUÉ SUBIÓ?",big="POCAS ACCIONES",sub="libres para comprar",cards=["Porsche anunció que subiría su parte","Quienes apostaban a la baja debían recomprar","Fuente: CNNMoney, Bloomberg"])],
 lesson=["OJO CON LOS","PICOS RAROS"],
 subs=[S("Volkswagen fue la empresa más valiosa del mundo.","Volkswagen fue la empresa más valiosa del mundo."),
  S("En octubre de 2008 su acción subió más de cuatro veces en dos días y superó los € 1.000.","En octubre de dos mil ocho su acción subió más de cuatro veces en dos días y superó los mil euros."),
  S("Por un momento valió ≈ US$ 370.000 millones, más que Exxon Mobil.","Por un momento valió unos trescientos setenta mil millones de dólares, más que Exxon Mobil."),
  S("Casi todas sus acciones tenían dueño y quienes apostaban a la baja tuvieron que recomprar.","Casi todas sus acciones tenían dueño, y quienes apostaban a la baja tuvieron que recomprar."),
  S("Para tu robot: ojo con los picos raros."),FIN])]
json.dump(R,open('content_cortos_25dic.json','w'),ensure_ascii=False,indent=1)
for r in R: print(r['name'],sum(len(s[1].split()) for s in r['subs']))
