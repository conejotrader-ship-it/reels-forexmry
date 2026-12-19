import json
FIN=["Robot Trust Gold Mr. Y. Link en bio.","Robot Trust Gold, Míster Y. Link en bio."]
def S(v,s=None): return [v, s or v]
R=[
dict(name="SutterOro1848",page="v406_tiza_sutter_oro_1848",style="tiza",acc="#ffe58a",bpm=108,
 prog=[[38,"m"],[41,"M"],[36,"M"],[43,"m"]],
 hook=["EL DUEÑO","DEL ORO","QUEDÓ ARRUINADO"],
 blocks=[
  dict(h="24 DE ENERO DE 1848",big="ORO",sub="en el molino de Sutter, California",cards=["Lo vio James Marshall","Sutter quiso guardar el secreto","Fuente: History, EBSCO"]),
  dict(h="LA FIEBRE",big="750.000 LIBRAS",sub="de oro entre 1848 y 1855",cards=["San Francisco: <1.000 → 25.000","Miles llegaron a buscar oro","Fuente: Smithsonian"]),
  dict(h="EL DUEÑO",big="ARRUINADO",sub="invadieron sus tierras",cards=["Hacia 1852, casi sin nada","Sutter murió en 1880","Marshall murió pobre en 1885"])],
 lesson=["DESCUBRIR","NO ES GANAR"],
 subs=[S("El dueño del oro quedó arruinado."),
  S("En 1848, James Marshall vio oro en el molino de Sutter, en California.","En mil ochocientos cuarenta y ocho, James Marshall vio oro en el molino de Sutter, en California."),
  S("Sutter quiso guardar el secreto, pero se supo. Llegaron miles a buscar oro."),
  S("Invadieron sus tierras. Hacia 1852 casi no tenía nada, y Marshall murió pobre.","Invadieron sus tierras. Hacia mil ochocientos cincuenta y dos casi no tenía nada, y Marshall murió pobre."),
  S("Para tu robot: descubrir no es ganar."),FIN]),
dict(name="BoJ1_5pct",page="v407_neon_boj_1_5pct_18dic2026",style="neon",acc="#ffd23f",bpm=116,
 prog=[[36,"m"],[43,"M"],[41,"m"],[38,"m"]],
 hook=["JAPÓN SUBE","SU TASA","A 1,5 %"],
 blocks=[
  dict(h="VIERNES 18 DE DICIEMBRE",big="1,5 %",sub="nueva tasa del Banco de Japón",cards=["Venía de 1,25 %","La más alta desde 1995","Fuente: Reuters"]),
  dict(h="LA VOTACIÓN",big="7 – 2",sub="dos miembros querían esperar",cards=["Querían ver el efecto","de las subidas anteriores","Fuente: Reuters, investingLive"]),
  dict(h="EL YEN",big="≈ 161",sub="yenes por dólar tras la reunión",cards=["El yen siguió débil","Ueda: sin calendario fijo","Reuters: riesgo de intervención"])],
 lesson=["CUIDADO CON EL YEN","EN DÍAS DE BANCO"],
 subs=[S("Japón subió su tasa a 1,5 %.","Japón subió su tasa a uno coma cinco por ciento."),
  S("El viernes subió de 1,25 % a 1,5 %, el nivel más alto desde 1995.","El viernes subió de uno coma veinticinco a uno coma cinco por ciento, el nivel más alto desde mil novecientos noventa y cinco."),
  S("Fue 7 votos a 2. Dos miembros querían esperar.","Fue siete votos a dos. Dos miembros querían esperar."),
  S("Tras la reunión, el dólar valía ≈ 161 yenes. Ueda no dio un calendario.","Tras la reunión, el dólar valía unos ciento sesenta y un yenes. Ueda no dio un calendario."),
  S("Para tu robot: cuidado con el yen en días de banco central."),FIN]),
dict(name="Wirecard1900M",page="v408_teletipo_wirecard_1900m_2020",style="teletipo",acc="#ffb52e",bpm=118,
 prog=[[40,"m"],[38,"m"],[43,"M"],[36,"M"]],
 hook=["€ 1.900 MILLONES","PROBABLEMENTE","NO EXISTÍAN"],
 blocks=[
  dict(h="JUNIO DE 2020",big="€ 1.900 M",sub="no aparecían en las cuentas",cards=["Lo dijo su auditor, EY","Eran ≈ US$ 2.100 M","Fuente: Bloomberg, AFP"]),
  dict(h="LOS BANCOS",big="FALSO",sub="BPI y BDO, en Filipinas",cards=["Dijeron: no era cliente","Los documentos eran falsos","Fuente: Inquirer, Bloomberg"]),
  dict(h="22 DE JUNIO",big="≈ −90 %",sub="la acción en menos de una semana",cards=["Wirecard: «probablemente","no existen» esos fondos","Renunció su CEO, Braun"])],
 lesson=["VERIFICA TU SALDO","CON TU BROKER"],
 subs=[S("€ 1.900 millones que probablemente no existían.","Mil novecientos millones de euros que probablemente no existían."),
  S("En junio de 2020, el auditor de Wirecard no encontró € 1.900 millones.","En junio de dos mil veinte, el auditor de Wirecard no encontró mil novecientos millones de euros."),
  S("Dos bancos de Filipinas dijeron que no era cliente y que los documentos eran falsos."),
  S("Wirecard admitió que probablemente no existían. La acción cayó casi 90 % en días.","Wirecard admitió que probablemente no existían. La acción cayó casi noventa por ciento en días."),
  S("Para tu robot: verifica tu saldo con tu broker."),FIN])]
json.dump(R,open('content_cortos_19dic.json','w'),ensure_ascii=False,indent=1)
for r in R: print(r['name'],sum(len(s[1].split()) for s in r['subs']))
