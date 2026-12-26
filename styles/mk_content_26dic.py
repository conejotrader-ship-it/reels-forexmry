import json
FIN=["Robot Trust Gold Mr. Y. Link en bio.","Robot Trust Gold, Míster Y. Link en bio."]
def S(v,s=None): return [v, s or v]
R=[
dict(name="QuadrigaCX2018",page="v427_expediente_quadriga_2018",style="expediente",acc="#c8102e",bpm=104,
 prog=[[38,"m"],[34,"M"],[41,"M"],[38,"m"]],
 hook=["MURIÓ EL CEO","EL DINERO","NO ESTABA"],
 blocks=[
  dict(h="DICIEMBRE DE 2018",big="9 DIC",sub="murió en India el fundador de QuadrigaCX",cards=["Gerald Cotten tenía 30 años","Era el único con las claves, según su viuda","Fuente: NPR, CBC"]),
  dict(h="FEBRERO DE 2019",big="≈ US$ 190 M",sub="en cripto y otros fondos, sin acceso",cards=["Pidió protección ante acreedores","Su portátil estaba cifrado","Fuente: NPR, CBC"]),
  dict(h="LA INVESTIGACIÓN, 2020",big="PONZI",sub="según el regulador de Ontario (OSC)",cards=["> 76.000 clientes afectados","≈ C$ 169 M perdidos antes de su muerte","Fuente: OSC vía CoinDesk, Investment Executive"])],
 lesson=["NO DEPENDAS","DE ALGUIEN"],
 subs=[S("Murió el CEO. El dinero no estaba."),
  S("Murió en India el 9 de diciembre de 2018. Era el fundador de QuadrigaCX.","Murió en India el nueve de diciembre de dos mil dieciocho. Era el fundador de QuadrigaCX."),
  S("La plataforma dijo no poder acceder a ≈ US$ 190 millones. Pidió protección ante sus acreedores.","La plataforma dijo no poder acceder a unos ciento noventa millones de dólares. Pidió protección ante sus acreedores."),
  S("2020: el regulador de Ontario halló un Ponzi. Las pérdidas eran anteriores a su muerte.","Dos mil veinte: el regulador de Ontario halló un Ponzi. Las pérdidas eran anteriores a su muerte."),
  S("Para tu robot: no dependas de alguien."),FIN]),
dict(name="FacebookNasdaq2012",page="v428_crt_facebook_nasdaq_2012",style="crt",acc="#7dff9b",bpm=116,
 prog=[[40,"m"],[36,"M"],[43,"M"],[38,"m"]],
 hook=["≈ 30.000 ÓRDENES","ATASCADAS","EN FACEBOOK"],
 blocks=[
  dict(h="18 DE MAYO DE 2012",big="30 MIN",sub="de retraso en la apertura",cards=["Facebook salió a bolsa a US$ 38","Falló el sistema de Nasdaq","Fuente: CBS News, NPR"]),
  dict(h="LA CAUSA, SEGÚN LA SEC",big="> 30.000",sub="órdenes atascadas más de 2 horas",cards=["Una limitación de diseño","Usó órdenes solo hasta las 11:11 a. m.","Fuente: SEC"]),
  dict(h="LA MULTA",big="US$ 10 M",sub="la mayor contra una bolsa, según la SEC",cards=["Anunciada el 29 de mayo de 2013","Plan de US$ 62 M para clientes","Fuente: SEC, NPR, CBS News"])],
 lesson=["TEN UN","PLAN B"],
 subs=[S("30.000 órdenes atascadas en Facebook.","Treinta mil órdenes atascadas en Facebook."),
  S("En 2012 Facebook salió a bolsa a US$ 38. Abrió con media hora de retraso.","En dos mil doce, Facebook salió a bolsa a treinta y ocho dólares. Abrió con media hora de retraso."),
  S("Según la SEC: limitación de diseño. Más de 30.000 órdenes atascadas más de 2 horas.","Según la SEC: limitación de diseño. Más de treinta mil órdenes atascadas más de dos horas."),
  S("En 2013 la SEC multó a Nasdaq con US$ 10 millones, la mayor contra una bolsa.","En dos mil trece, la SEC multó a Nasdaq con diez millones de dólares, la mayor contra una bolsa."),
  S("Para tu robot: ten siempre un plan B."),FIN]),
dict(name="BitcoinNavidad50k",page="v429_holo_bitcoin_navidad_2026",style="holo",acc="#ffa733",bpm=120,
 prog=[[36,"M"],[41,"M"],[38,"m"],[43,"M"]],
 hook=["BITCOIN VUELVE","A ≈ US$ 50.000","EN NAVIDAD"],
 blocks=[
  dict(h="25 DE DICIEMBRE DE 2026",big="≈ US$ 50.000",sub="precio a las 09:35 GMT",cards=["Subió ≈ 12 % en 7 días","Sigue ≈ −45 % en 2026","Fuente: BBN Times (CoinGecko)"]),
  dict(h="ETF DE BITCOIN EN EE. UU.",big="+US$ 282 M",sub="entraron el 24 dic, según Farside",cards=["La mayor entrada desde el 8 dic","Lunes y martes hubo salidas","Fuente: Farside vía BBN Times"]),
  dict(h="LO NO CONFIRMADO",big="≈ US$ 56.000",sub="objetivo que ven algunos analistas",cards=["Es opinión, no un hecho","Festivos: poca liquidez (opinión)","Fuente: BeInCrypto vía BBN Times"])],
 lesson=["NO PERSIGAS","UN SOLO DÍA"],
 subs=[S("Bitcoin roza los US$ 50.000.","Bitcoin roza los cincuenta mil dólares."),
  S("Cotizó cerca de US$ 50.000, ≈ 12 % más en la semana. En el año cae casi la mitad.","Cotizó cerca de cincuenta mil dólares, doce por ciento más en la semana. En el año cae casi la mitad."),
  S("Los ETF de EE. UU. recibieron ≈ US$ 282 millones, la mayor entrada desde el 8 de diciembre.","Los ETF de Estados Unidos recibieron unos doscientos ochenta y dos millones, la mayor entrada desde el ocho de diciembre."),
  S("Algunos analistas ven ≈ US$ 56.000, pero es opinión, no un hecho.","Algunos analistas ven unos cincuenta y seis mil dólares, pero es opinión, no un hecho."),
  S("Para tu robot: no persigas un solo día."),FIN])]
json.dump(R,open('content_cortos_26dic.json','w'),ensure_ascii=False,indent=1)
for r in R: print(r['name'],sum(len(s[1].split()) for s in r['subs']))
