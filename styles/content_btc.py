# Reel especial 6 dic 2026 (pedido en vivo): caída de bitcoin por el rumor de que la IA rompió su criptografía.
S = lambda s, c=280, k=1400: min(c, max(90, int(k / len(s))))
def blk(t, b, tx, chips, src, c=280, k=1400):
    return (t, b, S(b, c, k), tx, 32, chips, src)
R.append(dict(n=371, scene=441, slug='bitcoin_rumor_ia_criptografia_dic2026', page='v371_glitch_bitcoin_rumor_ia', theme='glitch', hora='2026-12-06_noche', bpm=122, prog=[[40,"m"],[43,"M"],[45,"m"],[38,"M"]],
 name='BitcoinIA', hook='BITCOIN SE HUNDIÓ: ¿LA IA ROMPIÓ SU CIFRADO?',
 H0=dict(l='NOTICIA · DICIEMBRE 2026',b='≈ −30 %',s=170,u='BITCOIN EN CERCA DE 48 HORAS',c=['De ≈ US$ 59.000 a menos de 42.000','No hay prueba de que rompieran su cifrado']),
 B=[blk("LA ALERTA","NSA","avisó de avances que afectan parte de la criptografía",["Semana del 1 al 4 de diciembre","Pidió acelerar la migración","No mencionó a Bitcoin"],"fuente: TokenPost; The Star"),
    blk("EL RUMOR","4 DIC","un post en X disparó el miedo",["Lo publicó Martin Shkreli","Citó una fuente anónima","Decía que OpenAI tenía un hallazgo"],"fuente: Seoul Economic Daily"),
    blk("LA RESPUESTA","DESMENTIDO","OpenAI dijo no tener esos resultados",["Sin hackeo confirmado a Bitcoin","Sin robo de monedas confirmado","Dato al 5 de diciembre"],"fuente: Seoul Econ. Daily; TokenPost"),
    blk("EL GOLPE","US$ 1.800 M+","en posiciones apalancadas liquidadas",["La mayoría apostaba a la subida","El apalancamiento aceleró la caída","El miedo vende antes de verificar"],"fuente: Crypto Briefing"),
    blk("LA LECCIÓN","VERIFICA","antes de vender o comprar",["Busca la fuente original","Usa poco apalancamiento","Define tu riesgo antes"],"fuente: análisis propio")],
 END=("Un rumor puede mover el mercado","Tu robot debe tener un límite de riesgo"),
 subs=[("Bitcoin se hundió. ¿De verdad la inteligencia artificial rompió su cifrado?",)*2,
  ("La NSA ya había avisado de avances que afectan parte de la criptografía. No mencionó a Bitcoin.","La agencia de seguridad de Estados Unidos había avisado de avances que afectan parte de la criptografía. No mencionó a Bitcoin."),
  ("Luego, un post en X con una fuente anónima desató el pánico.","Luego, una publicación en equis, con una fuente anónima, desató el pánico."),
  ("OpenAI lo negó. No hay prueba de que alguien haya roto Bitcoin.",)*2,
  ("Aun así, se liquidaron más de 1.800 millones de dólares en posiciones apalancadas.","Aun así, se liquidaron más de mil ochocientos millones de dólares en posiciones apalancadas."),
  ("Cifras aproximadas, según medios. Es una noticia en desarrollo. Contenido educativo.",)*2,
  ("Para tu robot: ante un rumor, protege tu capital y limita el riesgo.",)*2],
 cover=("NOTICIA · DIC 2026","≈ −30 %","¿LA IA ROMPIÓ BITCOIN?","Lo que sí se sabe","VER LA VERDAD →")))
