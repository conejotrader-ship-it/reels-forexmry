import json
w=json.load(open('/home/claude/caja/words.json'));W=[[a,float(b),float(c)] for a,b,c in (x.split(' ') for x in w.split('|'))]
TL=json.load(open('/home/claude/caja/tl.json'));G='#FFC83D';R='#FF3B47';B='#FFFFFF'
S={"dur":48.6,"voice":"s509/voz.mp3","music":"s509/musica.mp3","music_db":-16,"words":W,"no_caps":[[45.15,49]],"tag":"Animación 3D",
"shots":[{"t":t,"src":"s509/track.mp4","ss":t,"from":[1.0,.5,.5],"to":[1.0,.5,.5]} for n,t in TL[:-1]],
"big":[{"t":0,"t1":2.6,"y":215,"lines":[["12,5 KG",215,G],["DE ORO",96,B]]},{"t":2.72,"t1":3.98,"y":215,"lines":[["¿ES TUYO?",190,G]]},
{"t":9.9,"t1":11.3,"y":560,"lines":[["FALSO",300,R]]},{"t":11.9,"t1":13.15,"y":560,"lines":[["NUNCA",210,B],["LO TUVO",170,R]]},
{"t":14.5,"t1":17.2,"y":215,"lines":[["SADO",230,G],["JAPÓN",120,B]]},{"t":17.36,"t1":19.3,"y":215,"lines":[["12,5 KG",215,G]]},
{"t":26.3,"t1":27.65,"y":215,"lines":[["30 S",260,B],["CON UNA MANO",84,G]]},{"t":29.15,"t1":29.78,"y":215,"lines":[["¡SÍ!",300,G]]},
{"t":30.1,"t1":32.7,"y":175,"lines":[["UNAS 600",205,B],["LO LOGRARON",100,G]]},{"t":33.65,"t1":35.15,"y":215,"lines":[["12 AÑOS",210,G]]},
{"t":37.15,"t1":39.2,"y":215,"lines":[["NO",300,R],["SE DEVOLVÍA",96,B]]},{"t":42.65,"t1":45.15,"y":215,"lines":[["2024",260,B],["FIN DEL RETO",96,R]]}],
"end":{"t":45.2,"lines":["¿TÚ LO HABRÍAS","LOGRADO?"],"act":"COMÉNTALO","y":1060},
"sfx":[["sfx/boom.mp3",0,-7],["sfx/whoosh.mp3",2.55,-12],["sfx/whoosh.mp3",3.95,-12],["sfx/boom.mp3",9.9,-5],["s509/glitch.wav",10.6,-17],["sfx/whoosh.mp3",13.05,-11],["sfx/boom.mp3",14.5,-10],["sfx/whoosh.mp3",19.2,-13],["s509/tic.wav",19.9,-12],["s509/tic.wav",22.6,-12],["sfx/boom.mp3",24.3,-12],
["s509/tic.wav",26.3,-9],["s509/tic.wav",26.6,-9],["s509/tic.wav",26.9,-9],["s509/clank.wav",27.16,-8],["s509/logro.wav",29.2,-12],["sfx/whoosh.mp3",29.7,-10],["s509/clank.wav",38.75,-12],["sfx/whoosh.mp3",39.2,-11],["s509/apaga.wav",43.8,-9],["sfx/whoosh.mp3",45.1,-12]]}
json.dump(S,open('/home/claude/cine/spec_509.json','w'),ensure_ascii=False,indent=1)
