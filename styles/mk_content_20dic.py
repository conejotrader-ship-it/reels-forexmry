import json
FIN=["Robot Trust Gold Mr. Y. Link en bio.","Robot Trust Gold, Míster Y. Link en bio."]
def S(v,s=None): return [v, s or v]
R=[
dict(name="Klondike1Tonelada",page="v409_lingotes_klondike_tonelada_1896",style="lingotes",acc="#ffd45c",bpm=106,
 prog=[[38,"m"],[43,"M"],[36,"M"],[41,"m"]],
 hook=["PARA BUSCAR ORO","DEBÍAS LLEVAR","UNA TONELADA"],
 blocks=[
  dict(h="AGOSTO DE 1896",big="ORO",sub="en Bonanza Creek, Yukón",cards=["Lo halló George Carmack","con dos socios tagish","Fuente: History, Canadian Enc."]),
  dict(h="LA REGLA",big="≈ 1 TONELADA",sub="de provisiones por persona",cards=["Para un año, sin morir de hambre","Solo la comida: ≈ 500 kg","Fuente: NPS, Canadian Enc."]),
  dict(h="LA FIEBRE",big="≈ 30.000",sub="llegaron a Dawson City",cards=["Salieron más de 100.000","Menos de la mitad llegó","Fuente: History.com"])],
 lesson=["SIN RESERVA","NO LLEGAS"],
 subs=[S("Para buscar oro, debías llevar una tonelada."),
  S("En agosto de 1896, George Carmack y dos socios hallaron oro en el Yukón.","En agosto de mil ochocientos noventa y seis, George Carmack y dos socios hallaron oro en el Yukón."),
  S("Canadá exigía provisiones para un año: cerca de una tonelada, para evitar muertes por hambre."),
  S("Más de 100.000 salieron. Menos de la mitad llegó, unos 30.000, y pocos se hicieron ricos.","Más de cien mil salieron. Menos de la mitad llegó, unos treinta mil, y pocos se hicieron ricos."),
  S("Para tu robot: sin reserva, no llegas."),FIN]),
dict(name="BitcoinMitad2026",page="v410_crt_bitcoin_mitad_2026_16dic",style="crt",acc="#ff7a45",bpm=118,
 prog=[[40,"m"],[36,"m"],[43,"M"],[38,"m"]],
 hook=["BITCOIN PERDIÓ","LA MITAD","EN 2026"],
 blocks=[
  dict(h="MIÉRCOLES 16 DE DICIEMBRE",big="≈ 44.000",sub="dólares por bitcoin",cards=["Empezó 2026 en US$ 87.647","Cerca de su mínimo en casi 3 años","Fuente: Bloomberg"]),
  dict(h="COMPARACIÓN EN 2026",big="−50 %",sub="bitcoin; el oro, ≈ −15 %",cards=["Acciones del mundo: ≈ +0,5 %","Petróleo Brent: +37 % o más","Fuente: Bloomberg"]),
  dict(h="LOS ETF DE EE. UU.",big="> US$ 7.000 M",sub="de salidas netas en 2026",cards=["Primer año de retiradas netas","Analistas temen más ventas","Eso es opinión, no un hecho"])],
 lesson=["MIDE EL RIESGO","DE CADA ACTIVO"],
 subs=[S("Bitcoin perdió la mitad de su valor en 2026."),
  S("El 16 de diciembre rondaba 44.000 dólares. Empezó el año en casi 88.000.","El dieciséis de diciembre rondaba cuarenta y cuatro mil dólares. Empezó el año en casi ochenta y ocho mil."),
  S("Según Bloomberg, el oro cayó ≈ 15 % y las bolsas subieron ≈ 0,5 %.","Según Bloomberg, el oro cayó cerca de quince por ciento y las bolsas subieron medio punto."),
  S("De los ETF de bitcoin de EE. UU. salieron más de 7.000 millones. Hay temor de más ventas.","De los ETF de bitcoin de Estados Unidos salieron más de siete mil millones de dólares. Algunos temen más ventas."),
  S("Para tu robot: mide el riesgo de cada activo."),FIN]),
dict(name="SantaClausRally",page="v411_reloj_santa_claus_rally",style="reloj",acc="#ff5d6c",bpm=112,
 prog=[[36,"M"],[41,"M"],[43,"m"],[38,"M"]],
 hook=["¿EXISTE EL","RALLY DE","SANTA CLAUS?"],
 blocks=[
  dict(h="EL INDICADOR",big="5 + 2 DÍAS",sub="fin de diciembre y principio de enero",cards=["Lo bautizó Yale Hirsch, 1972","Stock Trader's Almanac","Fuente: Nasdaq/Forbes, LPL"]),
  dict(h="LOS DATOS",big="≈ 1,3 %",sub="subida media del S&P 500, desde 1950",cards=["Positivo ≈ 8 de cada 10 años","Hirsch: 17 de 20 años (1952–71)","Fuente: LPL, Nasdaq/Forbes"]),
  dict(h="LA DUDA",big="SIN CONSENSO",sub="unos estudios sí, otros no",cards=["Hay estudios que lo ven","y otros que no hallan efecto","Fuente: Nasdaq/Forbes"])],
 lesson=["UNA RACHA","NO ES REGLA"],
 subs=[S("¿Existe de verdad el rally de Santa Claus?"),
  S("Son 5 días de diciembre y 2 de enero. Lo bautizó Yale Hirsch.","Son cinco días de diciembre y dos de enero. Lo bautizó Yale Hirsch."),
  S("Desde 1950 subió ≈ 1,3 %, casi 8 de cada 10 años.","Desde mil novecientos cincuenta subió uno coma tres por ciento, casi ocho de cada diez años."),
  S("Pero no hay consenso: unos estudios lo ven y otros no."),
  S("Para tu robot: una racha no es una regla."),FIN])]
json.dump(R,open('content_cortos_20dic.json','w'),ensure_ascii=False,indent=1)
for r in R: print(r['name'],sum(len(s[1].split()) for s in r['subs']))
