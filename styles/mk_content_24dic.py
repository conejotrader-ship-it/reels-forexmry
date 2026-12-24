import json
FIN=["Robot Trust Gold Mr. Y. Link en bio.","Robot Trust Gold, Míster Y. Link en bio."]
def S(v,s=None): return [v, s or v]
R=[
dict(name="OroBajoWTC2001",page="v421_billete_oro_bajo_wtc_2001",style="billete",acc="#14503a",bpm=104,
 prog=[[38,"m"],[34,"M"],[41,"M"],[38,"m"]],
 hook=["≈ 12 TONELADAS","DE ORO","ENTERRADAS"],
 blocks=[
  dict(h="11 DE SEPTIEMBRE DE 2001",big="≈ 12 t",sub="de oro en bóvedas del World Trade Center",cards=["≈ 3.800 barras de 100 onzas","Y ≈ 30 millones de onzas de plata","Fuente: Reuters (Dawn), Risk.net"]),
  dict(h="30 DE OCTUBRE DE 2001",big="7 SEMANAS",sub="atrapado entre los escombros",cards=["Lo custodiaba el Bank of Nova Scotia","Respaldaba contratos de futuros (Comex)","Fuente: Reuters (Dawn, NZ Herald)"]),
  dict(h="EL MERCADO",big="CASI NADA",sub="el efecto en los precios fue mínimo",cards=["Era ≈ 2 % del oro que se negocia al día","Agentes armados y camiones blindados","Fuente: Reuters (Dawn)"])],
 lesson=["TEN UN","PLAN B"],
 subs=[S("Doce toneladas de oro, enterradas siete semanas.","Doce toneladas de oro, enterradas siete semanas."),
  S("En 2001, bajo el World Trade Center había ≈ 12 toneladas de oro y mucha plata.","En dos mil uno, bajo el World Trade Center había unas doce toneladas de oro y mucha plata."),
  S("Quedó atrapado siete semanas. Agentes armados lo sacaron en camiones blindados.","Quedó atrapado siete semanas. Agentes armados lo sacaron en camiones blindados."),
  S("El mercado casi ni se movió: era ≈ 2 % del oro que se negocia a diario.","El mercado casi ni se movió: era cerca de dos por ciento del oro que se negocia a diario."),
  S("Para tu robot: ten siempre un plan B."),FIN]),
dict(name="InflacionPCE3_4",page="v422_montana_pce_inflacion_3_4_23dic",style="montana",acc="#ffcf3a",bpm=118,
 prog=[[40,"m"],[36,"M"],[43,"M"],[38,"m"]],
 hook=["INFLACIÓN","DE EE. UU.","SUBIÓ A 3,4 %"],
 blocks=[
  dict(h="23 DE DICIEMBRE DE 2026",big="3,4 %",sub="PCE subyacente de noviembre (anual)",cards=["Octubre: 3,3 %. Mensual: +0,2 %","PCE general: 3,8 % anual","Fuente: BEA vía FinanceFeeds, FXEmpire"]),
  dict(h="¿Y EL ORO?",big="≈ US$ 3.600",sub="casi no se movió tras el dato",cards=["Entre ≈ 3.580 y 3.620 la onza","Mínimo del martes: ≈ 3.568","Fuente: FinanceFeeds, FXEmpire"]),
  dict(h="LO QUE VIENE (EXPECTATIVA)",big="≈ 85 %",sub="de otra alza de la Fed en enero",cards=["Según CME FedWatch; no es una decisión","Oro: rumbo a su peor año desde 2013","Fuente: FXEmpire, PrimeXBT"])],
 lesson=["PAUSA EN","DÍAS DE DATOS"],
 subs=[S("Inflación de EE. UU.: 3,4 %.","Inflación en Estados Unidos: tres coma cuatro por ciento."),
  S("El PCE subyacente de noviembre fue 3,4 %, frente a 3,3 % en octubre.","El PCE subyacente de noviembre fue tres coma cuatro por ciento, frente a tres coma tres en octubre."),
  S("El oro casi no se movió: quedó cerca de US$ 3.600 la onza.","El oro casi no se movió: quedó cerca de tres mil seiscientos dólares la onza."),
  S("El mercado ve ≈ 85 % de otra alza en enero. Es expectativa, no decisión.","El mercado ve cerca de ochenta y cinco por ciento de otra alza en enero. Es expectativa, no decisión."),
  S("Para tu robot: cuidado en días de datos."),FIN]),
dict(name="ZillowAlgoritmo2021",page="v423_calor_zillow_algoritmo_2021",style="calor",acc="#ffb347",bpm=122,
 prog=[[36,"M"],[41,"M"],[38,"m"],[43,"M"]],
 hook=["SU ALGORITMO","COMPRABA CASAS","Y PERDIÓ ≈ 500 M"],
 blocks=[
  dict(h="ZILLOW OFFERS, 2021",big="≈ 9.700",sub="casas compradas en solo 3 meses",cards=["Un algoritmo ayudaba a fijar el precio","Vendió ≈ 3.000 en ese trimestre","Fuente: GeekWire (informe del 3.er trim.)"]),
  dict(h="2 DE NOVIEMBRE DE 2021",big="CERRÓ",sub="el negocio de comprar y revender casas",cards=["Su CEO: predecir precios superó lo previsto","Había invertido > US$ 1.000 M en 3 años","Fuente: CBS News, Boston Globe"]),
  dict(h="LA CUENTA",big="> US$ 500 M",sub="en rebajas de valor de las casas",cards=["Pérdida del trimestre ≈ US$ 380 M","Despidió a ≈ 25 % de su plantilla","Fuente: GeekWire, CBS News, Boston Globe"])],
 lesson=["PRUEBA TU","ROBOT EN CAOS"],
 subs=[S("Su algoritmo compraba casas y perdió ≈ US$ 500 M.","Su algoritmo compraba casas y perdió unos quinientos millones de dólares."),
  S("Zillow compró casi diez mil casas en un trimestre, con un algoritmo para los precios.","Zillow compró casi diez mil casas en un trimestre, con un algoritmo para los precios."),
  S("En noviembre de 2021 cerró el negocio: predecir precios fue más difícil de lo previsto.","En noviembre de dos mil veintiuno cerró el negocio: predecir precios fue más difícil de lo previsto."),
  S("Anotó rebajas por más de US$ 500 millones y despidió a una cuarta parte del personal.","Anotó rebajas por más de quinientos millones de dólares y despidió a una cuarta parte del personal."),
  S("Para tu robot: pruébalo también en mercados caóticos."),FIN])]
json.dump(R,open('content_cortos_24dic.json','w'),ensure_ascii=False,indent=1)
for r in R: print(r['name'],sum(len(s[1].split()) for s in r['subs']))
