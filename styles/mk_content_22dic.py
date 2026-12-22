import json
FIN=["Robot Trust Gold Mr. Y. Link en bio.","Robot Trust Gold, Míster Y. Link en bio."]
def S(v,s=None): return [v, s or v]
R=[
dict(name="MansaMusaOro1324",page="v415_mapa_mansa_musa_oro_cairo_1324",style="mapa",acc="#ffd45c",bpm=108,
 prog=[[38,"m"],[34,"M"],[41,"M"],[38,"m"]],
 hook=["UN REY HUNDIÓ","EL PRECIO","DEL ORO"],
 blocks=[
  dict(h="EL CAIRO, 1324",big="MANSA MUSA",sub="rey de Malí, rumbo a La Meca",cards=["Pasó por El Cairo en peregrinación","Gastó y regaló oro a manos llenas","Fuente: al-Umari, World History Commons"]),
  dict(h="LO QUE CONTÓ UN CRONISTA",big="≈ −12 %",sub="el oro frente a la plata en El Cairo",cards=["De ≈ 25 a ≈ 22 dirhams por mithqal","Cálculo propio con el texto de al-Umari","Hubo caída: está establecido"]),
  dict(h="¿MITO O DATO?",big="12 AÑOS ¿?",sub="solo lo dice un cronista",cards=["Otros cronistas hablan de caída, no de 12 años","US$ 400.000 M de fortuna: sin verificar","Fuente: Ancient Origins, Schultz"])],
 lesson=["VERIFICA ANTES","DE CREER"],
 subs=[S("Un rey hundió el precio del oro."),
  S("En 1324, Mansa Musa, rey de Malí, pasó por El Cairo rumbo a La Meca.","En mil trescientos veinticuatro, Mansa Musa, rey de Malí, pasó por El Cairo rumbo a La Meca."),
  S("Regaló y gastó tanto oro que, según un cronista, bajó ≈ 12 %.","Regaló y gastó tanto oro que, según un cronista, bajó cerca de doce por ciento."),
  S("Que duró 12 años está discutido, y sus US$ 400.000 millones no están verificados.","Que duró doce años está discutido, y sus cuatrocientos mil millones de dólares no están verificados."),
  S("Para tu robot: verifica antes de creer."),FIN]),
dict(name="RBAVendeOro",page="v416_holo_rba_vende_casi_mitad_oro",style="holo",acc="#5fe0ff",bpm=114,
 prog=[[40,"m"],[36,"M"],[43,"M"],[38,"m"]],
 hook=["AUSTRALIA VENDIÓ","CASI LA MITAD","DE SU ORO"],
 blocks=[
  dict(h="15 DE DICIEMBRE DE 2026",big="≈ 36 T",sub="de oro, un poco menos de la mitad",cards=["Lo informó el banco central (RBA)","Reuters: primera venta desde 1997","Fuente: RBA, Reuters, Al Jazeera"]),
  dict(h="EL PRECIO DE VENTA",big="US$ 4.140",sub="la onza, en promedio",cards=["≈ A$ 7.200 M recibidos","Vendió desde fines de septiembre","Fuente: discurso del RBA, 15 dic"]),
  dict(h="HOY",big="≈ US$ 3.620",sub="la onza el 21 de diciembre",cards=["RBA: «no refleja una visión del precio»","Ahora rebalanceará el oro con regularidad","Fuente: RBA, TradingEconomics"])],
 lesson=["REBALANCEA","CON REGLAS"],
 subs=[S("Australia vendió casi la mitad del oro."),
  S("El banco central de Australia vendió ≈ 36 toneladas, un poco menos de la mitad.","El banco central de Australia vendió unas treinta y seis toneladas, un poco menos de la mitad."),
  S("Cobró ≈ 7.200 millones australianos, a ≈ 4.140 dólares la onza.","Cobró unos siete mil doscientos millones australianos, a cuatro mil ciento cuarenta dólares la onza."),
  S("Hoy el oro ronda 3.620. El banco dice que no opinó sobre el precio.","Hoy el oro ronda tres mil seiscientos veinte. El banco dice que no opinó sobre el precio."),
  S("Para tu robot: rebalancea con reglas."),FIN]),
dict(name="DAOCodigoError",page="v417_ajedrez_the_dao_codigo_2016",style="ajedrez",acc="#7ff0d2",bpm=118,
 prog=[[36,"M"],[41,"M"],[38,"m"],[43,"M"]],
 hook=["UN CÓDIGO","PERDIÓ","> US$ 60 M"],
 blocks=[
  dict(h="MAYO DE 2016",big="≈ US$ 150 M",sub="juntó The DAO, con ≈ 11.000 inversores",cards=["Un fondo sin jefe: mandaba el código","Venta cerrada semanas antes del ataque","Fuente: The Block, Fortune"]),
  dict(h="17 DE JUNIO DE 2016",big="≈ 3,6 M ETH",sub="más de US$ 60 M, ≈ ⅓ del fondo",cards=["Fallo: retiraba antes de actualizar el saldo","Se cobraba varias veces en una jugada","Fuente: Fundación Ethereum, Fortune"]),
  dict(h="LA DECISIÓN",big="20 JUL 2016",sub="Ethereum revirtió la red (hard fork)",cards=["≈ 85–89 % de los votantes a favor","Otra parte siguió: Ethereum Classic","Atacante sin identificar entonces"])],
 lesson=["PRUEBA EL","CÓDIGO"],
 subs=[S("Un código perdió más de US$ 60 millones.","Un código perdió más de sesenta millones de dólares."),
  S("En 2016, un fondo que funcionaba con código juntó ≈ US$ 150 M.","En dos mil dieciséis, un fondo que funcionaba con código juntó unos ciento cincuenta millones de dólares."),
  S("Un atacante halló un fallo y sacó ≈ ⅓ del fondo: más de US$ 60 M.","Un atacante halló un fallo y sacó cerca de un tercio del fondo: más de sesenta millones de dólares."),
  S("La comunidad revirtió la red en julio, y otra parte siguió como Ethereum Classic."),
  S("Para tu robot: prueba bien el código."),FIN])]
json.dump(R,open('content_cortos_22dic.json','w'),ensure_ascii=False,indent=1)
for r in R: print(r['name'],sum(len(s[1].split()) for s in r['subs']))
