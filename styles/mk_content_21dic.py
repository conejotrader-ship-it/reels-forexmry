import json
FIN=["Robot Trust Gold Mr. Y. Link en bio.","Robot Trust Gold, Míster Y. Link en bio."]
def S(v,s=None): return [v, s or v]
R=[
dict(name="RoboOro1855",page="v412_plano_robo_oro_tren_1855",style="plano",acc="#ffd45c",bpm=110,
 prog=[[38,"m"],[36,"M"],[43,"M"],[38,"m"]],
 hook=["ROBARON ORO","Y DEJARON","PLOMO"],
 blocks=[
  dict(h="15 DE MAYO DE 1855",big="£12.000",sub="en oro, en un tren rumbo a París",cards=["Salió de London Bridge","En cajas fuertes con dos llaves","Fuente: Historic UK, BTP"]),
  dict(h="EL TRUCO",big="≈ 100 KG",sub="de oro cambiados por perdigones",cards=["Copiaron las llaves en cera","Con ayuda de gente del ferrocarril","Lo notaron al llegar a Francia"]),
  dict(h="EL FINAL",big="1857",sub="juicio en el Old Bailey, Londres",cards=["Uno no entregó el dinero prometido","La pareja de un cómplice habló","Fuente: Historic UK, BTP"])],
 lesson=["REVISA QUE","TODO CUADRE"],
 subs=[S("Robaron oro y dejaron plomo."),
  S("En 1855, un tren llevaba oro de Londres rumbo a París.","En mil ochocientos cincuenta y cinco, un tren llevaba oro de Londres rumbo a París."),
  S("La banda copió las llaves y cambió ≈ 100 kilos de oro por plomo.","La banda copió las llaves y cambió cerca de cien kilos de oro por plomo."),
  S("Uno se quedó el dinero de un cómplice, y la pareja de este habló."),
  S("Para tu robot: revisa que todo cuadre."),FIN]),
dict(name="MicronRecordCae",page="v413_ambar_micron_record_accion_cae",style="ambar",acc="#ffb000",bpm=116,
 prog=[[40,"m"],[43,"M"],[36,"M"],[38,"m"]],
 hook=["VENTAS RÉCORD","Y LA ACCIÓN","CAYÓ ≈ 6 %"],
 blocks=[
  dict(h="MICRON: MEMORIAS PARA IA",big="US$ 63.610 M",sub="ingresos de su último trimestre",cards=["Un año antes: US$ 13.640 M","+366 % en un año","Fuente: RTTNews, StockAnalysis"]),
  dict(h="VIERNES 18 DE DICIEMBRE",big="≈ −6 %",sub="la acción de Micron al cierre",cards=["Superó lo que esperaban","Prevé ≈ US$ 68.000 M el próximo","Fuente: AP, Yahoo Finance"]),
  dict(h="¿POR QUÉ CAYÓ?",big="LA VARA",sub="las expectativas eran muy altas",cards=["El mercado ya pedía mucho","Micron avisó presión en la demanda","Fuente: Yahoo Finance, AP"])],
 lesson=["BUENA NOTICIA","NO BASTA"],
 subs=[S("Ventas récord, y la acción cayó ≈ 6 %.","Ventas récord, y la acción cayó seis por ciento."),
  S("Micron, que hace memorias para IA, vendió casi 5 veces más que hace un año.","Micron, que hace memorias para inteligencia artificial, vendió casi cinco veces más que hace un año."),
  S("Superó lo esperado, pero el viernes su acción cayó ≈ 6 %.","Superó lo esperado, pero el viernes su acción cayó cerca de seis por ciento."),
  S("Según Yahoo Finance, las expectativas eran enormes.","Según Yahoo Finanzas, las expectativas eran enormes."),
  S("Para tu robot: una buena noticia no basta."),FIN]),
dict(name="RobinhoodInfinito",page="v414_burbujas_robinhood_dinero_infinito",style="burbujas",acc="#7ff0d2",bpm=120,
 prog=[[36,"M"],[41,"M"],[38,"m"],[43,"M"]],
 hook=["UN ERROR DABA","DINERO","«INFINITO»"],
 blocks=[
  dict(h="NOVIEMBRE DE 2019",big="ROBINHOOD",sub="una app de inversión de EE. UU.",cards=["Un fallo daba deuda de más","En Reddit: «dinero infinito»","Fuente: Bloomberg, TechCrunch"]),
  dict(h="LO QUE PRESUMIÓ UN USUARIO",big="US$ 1.000.000",sub="de posición con solo US$ 4.000",cards=["250 veces su depósito","Era deuda, no ganancia","Fuente: Bloomberg, TechCrunch"]),
  dict(h="Y EL GOLPE",big="US$ 50.000",sub="de poder de compra, perdidos",cards=["Apostó contra Apple y falló","Robinhood restringió cuentas","Fuente: TechCrunch"])],
 lesson=["LA DEUDA","MULTIPLICA TODO"],
 subs=[S("Un error daba dinero «infinito»."),
  S("En 2019, un fallo de la app Robinhood dejaba operar con deuda de más.","En dos mil diecinueve, un fallo de la app Robinhood dejaba operar con deuda de más."),
  S("Uno presumió una posición de US$ 1 millón con solo 4.000.","Uno presumió una posición de un millón de dólares con solo cuatro mil."),
  S("Otro apostó US$ 50.000 prestados contra Apple y los perdió.","Otro apostó cincuenta mil prestados contra Apple, y los perdió."),
  S("Para tu robot: la deuda multiplica las pérdidas."),FIN])]
json.dump(R,open('content_cortos_21dic.json','w'),ensure_ascii=False,indent=1)
for r in R: print(r['name'],sum(len(s[1].split()) for s in r['subs']))
