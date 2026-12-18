import json
FIN=["Robot Trust Gold Mr. Y. Link en bio.","Robot Trust Gold, Míster Y. Link en bio."]
def S(v,s=None): return [v, s or v]
R=[
dict(name="NewtonMaresDelSur",page="v403_periodico_newton_mares_del_sur_1720",style="periodico",acc="#c8102e",bpm=104,
 prog=[[38,"m"],[41,"M"],[36,"M"],[43,"m"]],
 hook=["NEWTON PERDIÓ","UNA FORTUNA","EN LA BOLSA"],
 blocks=[
  dict(h="LONDRES, 1720",big="£128 → £1.050",sub="la acción South Sea en meses",cards=["Una fiebre de comprar","Newton vendió con ganancia","Fuente: Smithsonian, Oxford"]),
  dict(h="EL ERROR",big="COMPRÓ DE NUEVO",sub="ya cerca del máximo",cards=["La acción seguía subiendo","Volvió a entrar muy caro","Fuente: Physics Today"]),
  dict(h="DICIEMBRE DE 1720",big="£124",sub="la acción, bajo su precio de enero",cards=["Se le atribuyen ≈ £20.000","La cifra es discutida","Fuente: Oxford, Smithsonian"])],
 lesson=["NO PERSIGAS","EL PRECIO"],
 subs=[S("Newton perdió una fortuna en la bolsa."),
  S("En 1720 la acción South Sea saltó de £128 a £1.050. Newton vendió con ganancia.","En 1720 la acción South Sea saltó de ciento veintiocho libras a mil cincuenta. Newton vendió con ganancia."),
  S("Pero la acción siguió subiendo y volvió a comprar, ya cerca del máximo."),
  S("En diciembre valía £124. A Newton se le atribuyen ≈ £20.000 perdidos.","En diciembre valía ciento veinticuatro libras. A Newton se le atribuyen unas veinte mil libras perdidas."),
  S("Para tu robot: no persigas el precio."),FIN]),
dict(name="BoE4pct",page="v404_base_banco_inglaterra_4pct_17dic2026",style="base",acc="#ffc83d",bpm=112,
 prog=[[36,"m"],[43,"M"],[41,"m"],[38,"m"]],
 hook=["UN SOLO VOTO","MANTUVO LA TASA","EN 4 %"],
 blocks=[
  dict(h="JUEVES 17 DE DICIEMBRE",big="4 %",sub="tasa del Banco de Inglaterra",cards=["Se mantuvo sin cambios","Venía de subir el 5 de noviembre","Fuente: Euronews, AP"]),
  dict(h="LA VOTACIÓN",big="5 – 4",sub="nueve miembros del comité",cards=["5 votaron mantener","4 querían subir a 4,25 %","Fuente: Euronews, Newshub"]),
  dict(h="LO QUE SIGUE",big="4 FEB 2027",sub="próxima decisión del banco",cards=["Fecha según Euronews","Tasas altas suelen pesar en el oro","El oro no paga intereses"])],
 lesson=["DÍAS DE BANCO","CENTRAL: CUIDADO"],
 subs=[S("Un solo voto frenó una subida de tasas.","Un solo voto frenó una subida de tasas."),
  S("El jueves, el Banco de Inglaterra dejó su tasa en 4 %, sin cambios.","El jueves, el Banco de Inglaterra dejó su tasa en cuatro por ciento, sin cambios."),
  S("Cinco miembros votaron mantener y cuatro querían subirla a 4,25 %.","Cinco miembros votaron mantener y cuatro querían subirla a cuatro con veinticinco por ciento."),
  S("La próxima decisión será el 4 de febrero. Las tasas altas suelen pesar sobre el oro.","La próxima decisión será el cuatro de febrero. Las tasas altas suelen pesar sobre el oro."),
  S("Para tu robot: cuidado en días de banco central."),FIN]),
dict(name="FlashCrash2010",page="v405_comic_flash_crash_algoritmo_2010",style="comic",acc="#ff5d6c",bpm=120,
 prog=[[40,"m"],[38,"m"],[43,"M"],[36,"M"]],
 hook=["UN ALGORITMO","VENDIÓ US$ 4.100 M","EN 20 MINUTOS"],
 blocks=[
  dict(h="6 DE MAYO DE 2010",big="US$ 4.100 M",sub="una sola orden de venta",cards=["≈ 75.000 contratos E-mini","La lanzó una gestora de fondos","Fuente: CSMonitor, IEEE"]),
  dict(h="EL ALGORITMO",big="20 MIN",sub="vendió sin mirar el precio",cards=["Vendía ≈ 9 % del volumen","Sin importar precio ni tiempo","Antes: al menos 5 horas"]),
  dict(h="LA CAÍDA",big="−9 %",sub="el Dow, a media tarde",cards=["Cerró ≈ −3 %","Muchas acciones se recuperaron","Detonante, no única causa"])],
 lesson=["PONLE LÍMITE","AL PRECIO"],
 subs=[S("US$ 4.100 M en 20 minutos.","Cuatro mil cien millones en veinte minutos."),
  S("En 2010, una gestora lanzó una orden de venta de US$ 4.100 M.","En 2010, una gestora lanzó una orden de venta de cuatro mil cien millones de dólares."),
  S("El robot vendió todo sin mirar el precio. Una venta anterior tardó al menos 5 horas.","El robot vendió todo sin mirar el precio. Una venta anterior tardó al menos cinco horas."),
  S("El Dow llegó a caer ≈ 9 %. Fue el detonante, no la única causa.","El Dow llegó a caer nueve por ciento. Fue el detonante, no la única causa."),
  S("Para tu robot: ponle límite al precio."),FIN])]
json.dump(R,open('content_cortos_18dic.json','w'),ensure_ascii=False,indent=1)
for r in R: print(r['name'],sum(len(s[1].split()) for s in r['subs']))
