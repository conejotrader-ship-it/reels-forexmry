import json
FIN=["Robot Trust Gold Mr. Y. Link en bio.","Robot Trust Gold, Míster Y. Link en bio."]
def S(v,s=None): return [v, s or v]
R=[
dict(name="SanJoseGaleon1708",page="v418_camara_galeon_san_jose_1708",style="camara",acc="#b388ff",bpm=104,
 prog=[[38,"m"],[34,"M"],[41,"M"],[38,"m"]],
 hook=["UN GALEÓN","HUNDIDO","¿US$ 20.000 M?"],
 blocks=[
  dict(h="1708, FRENTE A CARTAGENA",big="≈ 600",sub="murieron; solo 11 sobrevivieron",cards=["El galeón San José llevaba oro,","plata y esmeraldas","Fuente: HISTORY, The Art Newspaper"]),
  dict(h="¿CUÁNTO VALE?",big="US$ 7–20 MIL M",sub="son estimaciones, nadie lo tasó",cards=["Una caza-tesoros habla de ≈ 7.000–18.000 M","Una historiadora: cifras «casi sin sentido»","Fuente: The Week, HISTORY"]),
  dict(h="HOY, EN COLOMBIA",big="3 MONEDAS",sub="y un cañón y una taza, en 2025",cards=["Ubicado hacia 2015, a ≈ 600 m","Siguen las disputas legales","Fuente: The Art Newspaper (mayo 2026)"])],
 lesson=["GANANCIA SIN","COBRAR NO CUENTA"],
 subs=[S("Un galeón hundido: ¿hasta US$ 20.000 millones?","Un galeón hundido: ¿veinte mil millones?"),
  S("En 1708, el galeón San José se hundió frente a Cartagena con oro, plata y esmeraldas.","En mil setecientos ocho, el galeón San José se hundió frente a Cartagena con oro, plata y esmeraldas."),
  S("Se habla de US$ 7.000 a 20.000 millones, pero son estimaciones: nadie lo ha tasado.","Se habla de siete mil a veinte mil millones de dólares, pero son estimaciones: nadie lo ha tasado."),
  S("Colombia lo ubicó hacia 2015. En 2025 sacó un cañón, una taza y tres monedas.","Colombia lo ubicó hacia dos mil quince. En dos mil veinticinco sacó un cañón, una taza y tres monedas."),
  S("Para tu robot: ganancia sin cobrar no cuenta."),FIN]),
dict(name="OroMinimoTresSemanas",page="v419_noticiero_oro_minimo_tres_semanas",style="noticiero",acc="#ffd45c",bpm=116,
 prog=[[40,"m"],[36,"M"],[43,"M"],[38,"m"]],
 hook=["EL ORO TOCÓ","MÍNIMO DE","3 SEMANAS"],
 blocks=[
  dict(h="22 DE DICIEMBRE DE 2026",big="≈ US$ 3.583",sub="la onza, cayó casi 1 % en el día",cards=["Mínimo en casi tres semanas","Entre 3.580 y 3.600 según la hora","Fuente: Reuters vía Kitco, IndexBox"]),
  dict(h="LO QUE PESA, SEGÚN REUTERS",big="DÓLAR FUERTE",sub="y apuestas a más alzas de la Fed",cards=["Fed subió a 4–4,25 % el 9 de diciembre","≈ 85 % de otra alza en enero (CME FedWatch)","Es una expectativa, no una decisión"]),
  dict(h="EN LO QUE VA DE 2026",big="≈ −16 %",sub="el oro, por ahora",cards=["Podría ser su peor año desde 2013","El año aún no cierra","Fuente: Finway, Reuters"])],
 lesson=["MIRA EL","CALENDARIO"],
 subs=[S("El oro tocó mínimo de tres semanas.","El oro tocó mínimo de tres semanas."),
  S("Ayer cayó casi 1 %, a unos US$ 3.583 la onza, según Reuters.","Ayer cayó casi uno por ciento, a unos tres mil quinientos ochenta y tres dólares la onza, según Reuters."),
  S("El mercado ve ≈ 85 % de otra alza en enero. Es expectativa, no decisión.","El mercado ve cerca de ochenta y cinco por ciento de otra alza en enero. Es expectativa, no decisión."),
  S("En 2026 pierde ≈ 16 %: podría ser su peor año desde 2013.","En dos mil veintiséis pierde cerca de dieciséis por ciento: podría ser su peor año desde dos mil trece."),
  S("Para tu robot: mira el calendario de la Fed."),FIN]),
dict(name="AleynikovCodigoGoldman",page="v420_glitch_aleynikov_codigo_goldman",style="glitch",acc="#fcee0a",bpm=122,
 prog=[[36,"M"],[41,"M"],[38,"m"],[43,"M"]],
 hook=["LO ACUSARON","DE COPIAR","500.000 LÍNEAS"],
 blocks=[
  dict(h="GOLDMAN SACHS, 2009",big="500.000",sub="líneas de código de trading rápido",cards=["Sergey Aleynikov, programador del banco","Se iba a una startup de Chicago (Teza)","Fuente: TechCrunch, Reuters"]),
  dict(h="DICIEMBRE DE 2010",big="8 AÑOS",sub="de prisión: lo condenó un jurado",cards=["Según la acusación, copió el código","Teza no fue acusada","Fuente: Reuters (Irish Times)"]),
  dict(h="EL TRIBUNAL, 2012",big="ANULADO",sub="la apelación revirtió el fallo",cards=["El código es «intangible», dijo el tribunal","Esa ley no lo trataba como bien robado","Fuente: Justia (2.º Circuito), TechCrunch"])],
 lesson=["PROTEGE","TU CÓDIGO"],
 subs=[S("Lo acusaron de copiar 500.000 líneas de código.","Lo acusaron de copiar quinientas mil líneas."),
  S("Aleynikov, programador de Goldman, se fue a una startup. Según los fiscales, copió el código.","Aleynikov, programador de Goldman, se fue a una startup. Según los fiscales, copió el código."),
  S("En 2010 un jurado lo condenó a ocho años de prisión.","En dos mil diez un jurado lo condenó a ocho años de prisión."),
  S("En 2012 el tribunal anuló el fallo: esa ley no cubría el código.","En dos mil doce el tribunal anuló el fallo: esa ley no cubría el código."),
  S("Para tu robot: protege y respalda tu código."),FIN])]
json.dump(R,open('content_cortos_23dic.json','w'),ensure_ascii=False,indent=1)
for r in R: print(r['name'],sum(len(s[1].split()) for s in r['subs']))
