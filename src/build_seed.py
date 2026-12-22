import json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from content_mat import MAT
from content_eng import ENG, NAT, ENV
from content_len import LEN, SOC, FR, DIG
from content_vocab import VOCAB
from spelling_bee import SPELLING

OUT = os.path.join(os.path.dirname(__file__), "seed")
os.makedirs(OUT, exist_ok=True)
for _f in os.listdir(OUT):  # empezar limpio: así un tema borrado no queda viejo en la página
    if _f.endswith(".json"): os.remove(os.path.join(OUT, _f))
writes = []

def put(coll, did, data):
    path = os.path.join(OUT, f"{coll}__{did}.json")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False)
    writes.append({"op": "set", "collection": coll, "doc_id": did, "file_path": path})

# Fecha en que cada tema llegó desde Teams (los nuevos salen primero en el plan).
ADDED = {**{k: "2026-09-29" for k in ("s-nombres", "f-lieux", "f-temps", "f-valise", "f-activites", "f-jours", "d-word")},
         **{k: "2026-10-03" for k in ("l-verbo", "m-propiedades")},
         "m-mult2": "2026-10-27", "n-digquiz": "2026-10-29", "d-word": "2026-10-29",
         **{k: "2026-10-09" for k in ("l-conjugacion", "l-silaba", "s-autoridades")},
         **{k: "2026-10-14" for k in ("v-forces", "v-magnets", "s-tradiciones")},
         "m-azar": "2026-10-18", "s-turismo": "2026-10-20", "d-iconos": "2026-10-22", "l-teatro": "2026-10-23", "l-shakespeare": "2026-11-10", "n-energy": "2026-11-11", "v-weather": "2026-11-16", **{k: "2026-11-18" for k in ("m-mult10", "m-mult2c", "l-rimas", "e-unit7verbs")}, "s-ocupaciones": "2026-11-19", "e-pastreg": "2026-12-07", "v-savewater": "2026-11-25", "s-trabajoregiones": "2026-11-26", "m-patron": "2026-11-27", "s-derechos": "2026-12-01", "m-area": "2026-12-02", "m-reparto": "2026-12-14", "s-simbolos": "2026-12-22", "l-silaba": "2026-12-16", **{k: "2026-12-06" for k in ("l-avisos", "l-entonacion", "s-lugares")},
         **{k: "2026-11-02" for k in ("m-sabores", "s-sabores", "l-sabores", "e-therewas", "e-tens")}}
def quiz_item(q):
    if q[1] == "escribir":
        return {"q": q[0], "w": q[2], "e": q[3]}
    if q[1] == "razonar":
        return {"q": q[0], "r": q[2], "e": q[3]}
    return dict({"q": q[0], "o": q[1], "a": q[2], "e": q[3]}, **({"listen": q[4]} if len(q) > 4 else {}))
order = 0
for group in (MAT, ENG, NAT, ENV, LEN, SOC, FR, DIG):
    for t in group:
        order += 1
        assert len(t["quiz"]) >= 3, t["id"]
        for q in t["quiz"]:
            if q[1] == "escribir":  # v13: (pregunta, "escribir", ["respuesta", "otra forma"], explicación)
                assert isinstance(q[2], list) and q[2], (t["id"], q[0])
            elif q[1] == "razonar":  # v13: (pregunta, "razonar", "respuesta modelo", explicación)
                assert isinstance(q[2], str) and q[2], (t["id"], q[0])
            else:
                assert 0 <= q[2] < len(q[1]), (t["id"], q[0])
        put("topics", t["id"], {
            "subject": t["s"], "quim": t["q"], "status": t["st"], "priority": t["p"],
            "title": t["t"], "kid": t["kid"], "points": t["pts"],
            "quiz": [quiz_item(q) for q in t["quiz"]],
            "videos": [{"title": v[0], "yt": v[1]} for v in t.get("videos", [])],
            "listen": t.get("listen", []), "table": t.get("table"),
            "order": order, "added": ADDED.get(t["id"], "2026-09-26"), "source": "teams"})

for i, g in enumerate(VOCAB):
    put("vocab", g["id"], {"name": g["name"], "week": g["week"], "note": g.get("note", ""), "order": i,
        "words": [{"w": w[0], "es": w[1], "emoji": w[2], "type": w[3], "ex": w[4]} for w in g["words"]]})

ANIMALS = [
 ("butterfly", "🦋", "small and colorful", "two wings and six legs", "fly"),
 ("ladybug", "🐞", "small and red", "black spots and six legs", "fly"),
 ("bee", "🐝", "small, yellow and black", "two wings and six legs", "make honey"),
 ("ant", "🐜", "tiny and black", "six legs and two antennae", "carry food"),
 ("spider", "🕷️", "small and black", "eight legs", "make webs"),
 ("snail", "🐌", "slow", "a shell", "crawl"),
 ("worm", "🪱", "long and brown", "no legs", "dig in the soil"),
 ("caterpillar", "🐛", "long and green", "many legs", "eat leaves"),
 ("grasshopper", "🦗", "green", "six long legs", "jump very high"),
 ("frog", "🐸", "green", "four legs", "jump and swim"),
]
put("meta", "week", {"start": "2026-12-21", "end": "2026-12-25", "label": "Semana del 21 al 25 de diciembre",
  "ing": {"goals": ["Jueves 7 de enero: TAREA #1 de Sociales (pegar las 9 banderas en orden en el cuaderno)",
                    "Simple Past regular verbs: reglas de -ed y negativas con didn't",
                    "Siempre: las 12 palabras de la Unit 7, was / were, pronouns y present simple"],
          "topics": ["e-pastreg", "e-unit7verbs", "v-savewater", "v-weather", "e-tens", "e-therewas", "e-waswere", "e-garden", "e-spelling", "e-pronouns", "e-simple", "e-continuous"],
          "vocab": ["unit7verbs", "garden", "animalparts", "describe"]},
  "animals": [{"w": a[0], "emoji": a[1], "is": a[2], "has": a[3], "can": a[4]} for a in ANIMALS]})

put("meta", "spelling", {"title": "4th Grade Spelling Bee Study List", "words": SPELLING})

# Música (MÚSICA 4C): videos para practicar la melódica con el piano del centro.
put("meta", "musica", {"songs": [
  {"id": "carol", "n": 3, "title": "Carol of the Bells", "yt": "gktRgB-l_PA", "key": "", "added": "2026-11-16",
   "task": "Canción 3 (la que están aprendiendo ahora): el Mister compartió este video (tutorial lento con partitura) para practicar. Empieza despacio y sube la velocidad poco a poco.",
   "plan": [{"r": 0.5, "min": 5}, {"r": 0.65, "min": 5}, {"r": 0.75, "min": 5}], "rest": 1}],
  "note": "Canción actual: «Carol of the Bells» (canción 3). El video está en Teams (Música 4C, canal General)."})

events = [
 ("ev-0107-soctarea1", "2027-01-07", "soc", "tarea", "Sociales: TAREA #1 – Evolución histórica de la bandera, en el CUADERNO (vence jueves 7/01, 9:30)",
  "La Miss Mónica dejó la tarea para después de vacaciones (Teams → Sociales → Tareas, vale 10 puntos). Papá te imprime la hoja con las 9 banderas. Tú las recortas y las pegas en tu cuaderno en ORDEN CRONOLÓGICO: desde la primera (1809) hasta la de hoy (1900). Antes de pegar, repasa: 1) mira el video, 2) lee los puntos (ahí están las 9 banderas en orden), 3) responde las preguntas. El orden lo decides tú solito.", ["s-simbolos"]),
 ("ev-1216-socti1", "2026-12-16", "soc", "leccion", "Sociales: Trabajo individual #1 – evolución de la bandera y el escudo (miércoles 16/12)",
  "La Miss Mónica pidió traer impresos 2 archivos: el Trabajo individual #1 de la semana 34 y la hoja de anexos «Escudo y bandera». Papá te los imprime. El trabajo se hace en clase y vale 10 puntos: ordenar cómo cambió la bandera, unir fechas del escudo y escoger la respuesta correcta. Hoy también revisa el CUADERNO de Sociales: debe estar al día con las actividades pegadas. Repasa: 1) mira el video, 2) lee los puntos, 3) responde las preguntas.", ["s-simbolos"]),
 ("ev-1217-lentarea10", "2026-12-17", "len", "tarea", "Lengua: TAREA #10 – recortar y pegar palabras (vence jueves 17/12, 23:59)",
  "La Miss Andrea pide recortar y pegar 5 palabras agudas, 5 graves, 5 esdrújulas y 5 sobresdrújulas. Después se toma foto y se sube a Teams, y se presenta en físico. Busca las palabras en revistas o periódicos, di cada una en voz alta y cuenta las sílabas antes de pegarla. Ojo: la Miss baja 0,10 por cada falta de ortografía. Primero repasa el tema: 1) mira el video, 2) lee los puntos, 3) responde las preguntas.", ["l-silaba"]),
 ("ev-1217-mattarea10", "2026-12-17", "mat", "tarea", "Matemática: TAREA N°10 en hojas de carpeta (vence jueves 17/12, 13:30)",
  "La Miss Patricia la publicó el lunes 14/12 (Teams → Matemáticas → Tareas). Es 1 hoja con 3 partes: 1) área de rectángulos (largo × ancho); 2) repartos en grupos: cuántos hay en cada grupo y cuántos sobran; 3) multiplicaciones de 3 cifras por 2 cifras. Papá te imprime la hoja y la pones en tu carpeta. Antes de hacerla, repasa los 3 temas: 1) mira el video, 2) lee los puntos, 3) responde las preguntas. La tarea la haces tú solito.", ["m-area", "m-reparto", "m-mult2c"]),
 ("ev-1207-lenacum", "2026-12-07", "len", "leccion", "Lengua: LECCIÓN ACUMULATIVA del II parcial (lunes 7/12)",
  "Temas que publicó la Miss Andrea (jueves 3/12): sílaba tónica y átona; agudas, graves y esdrújulas; definición de coplas, rimas y amorfinos; análisis de rimas y coplas (cantidad de versos y rimas); avisos clasificados y sus partes; entonación: oraciones afirmativas, interrogativas y exclamativas; signos: punto aparte, interrogación y exclamación. Estudia también con tu cuaderno, el libro, las actividades asincrónicas, los trabajos individuales y las tareas. Cada tema: 1) mira el video, 2) lee los puntos, 3) responde las preguntas.", ["l-silaba", "l-rimas", "l-avisos", "l-entonacion"]),
 ("ev-1208-fvbaile", "2026-12-08", "Formación de Vida", "otro", "Formación de Vida: baile de Adviento (martes 8/12, cuenta como nota)",
  "La Miss Sheyla pide practicar la coreografía hasta el minuto 1 del video que está en Teams (Formación de Vida → General, publicación «ADVIENTO 4to MARTES 08 DICIEMBRE»). Practica 10 minutos cada día con papá o mamá.", []),
 ("ev-1214-socacum", "2026-12-14", "soc", "leccion", "Sociales: LECCIÓN ACUMULATIVA 2P-2Q (lunes 14/12; se cambió del miércoles 9/12)",
  "La Miss Mónica avisó el miércoles 9/12 que la lección se toma el lunes 14 de diciembre. Temas que publicó: El turismo es súper importante; lugares y objetos que nos enseñan historias; cambios en la población; ¿en qué trabaja la gente de mi provincia? La Miss pide revisar también las actividades #6, 7 y 8 del cuaderno. Cada tema: 1) mira el video, 2) lee los puntos, 3) responde las preguntas.", ["s-turismo", "s-lugares", "s-ocupaciones", "s-trabajoregiones"]),
 ("ev-1208-matacum", "2026-12-08", "mat", "leccion", "Matemática: LECCIÓN ACUMULATIVA (martes 8/12)",
  "La Miss publicó los temas el 2/12: multiplicación por una y dos cifras; área de un rectángulo (concepto, fórmula y ejemplos); multiplicación abreviada (por 10, 100 y 1 000); problemas de razonamiento. Estudia también las tablas de multiplicar. Cada día: 1) mira el video, 2) lee los puntos, 3) responde las preguntas.", ["m-area", "m-mult2c", "m-mult2", "m-mult10", "m-probmult"]),
 ("ev-1202-socti9", "2026-12-02", "soc", "tarea", "Sociales: Trabajo individual #9 – Tipos de derechos (llevar impreso, miércoles 2/12, 9:00)",
  "Papá te imprime 2 archivos: el trabajo individual #9 y la hoja de anexos «Tipos de derechos». Llévalos mañana con tu nombre. El trabajo se hace en clase y vale 10 puntos. Repasa los 3 tipos de derechos: fundamentales, sociales-económicos-culturales y colectivos-del ambiente.", ["s-derechos"]),
 ("ev-1202-matasinc4", "2026-12-02", "mat", "tarea", "Matemática: Actividad asincrónica N°4 – problemas de multiplicar (vence miércoles 2/12, 23:59)",
  "Papá te imprime la hoja (1 hoja). Resuelve los problemas de razonamiento: escribe los datos, la operación (multiplicación por 2 cifras), la pregunta del problema y la respuesta. Hazla tú solito y luego papá te ayuda a subir la foto a Teams.", ["m-probmult", "m-mult2c"]),
 ("ev-1203-lentarea9", "2026-12-03", "len", "tarea", "Lengua: Tarea #9 en el CUADERNO de Lengua (vence jueves 3/12, 23:59)",
  "Copia la tarea en tu cuaderno de Lengua: 1) pega 5 anuncios clasificados (papá te ayuda a recortarlos de un periódico o revista); 2) escribe 2 oraciones afirmativas, 2 interrogativas (¿…?) y 2 exclamativas (¡…!), con mayúscula al inicio y sus signos. Luego papá te ayuda a subir la foto. ¡Lleva siempre tu cuaderno!", []),
 ("ev-1210-lacumquiz", "2026-12-10", "ing", "leccion", "Language Arts: CUMULATIVE QUIZ (jueves 10/12, 7:00)",
  "La Miss Sheyla publicó los temas (lunes 7/12, Teams → Language Arts → 4. Evaluation): 1) identificar los verbos regulares en Simple Past; 2) reconocer oraciones afirmativas y negativas en Simple Past. Cada día: 1) mira el video, 2) lee los puntos, 3) responde las preguntas.", ["e-pastreg", "e-unit7verbs"]),
 ("ev-1203-lapopquiz", "2026-12-03", "ing", "leccion", "Language Arts: quiz de Simple Past regular verbs (jueves 3/12)",
  "La Miss Sheyla dejó juegos para practicar para el quiz del jueves: ordenar oraciones en pasado (afirmativas) y oraciones negativas con didn't. Repasa las reglas de -ed y que después de didn't el verbo va sin -ed.", ["e-pastreg", "e-unit7verbs"]),
 ("ev-1130-efiasinc2", "2026-11-30", "Ed. Física", "tarea", "Ed. Física: Clase asincrónica – Actividad de Educación Física (vence lunes 30/11, 23:59)",
  "Es un Word de 2 hojas (Teams → Tareas → CLASE ASINCRONICAS → Mi trabajo): 1) escribe la palabra correcta (correr, saltar, lanzar, equilibrio o atrapar); 2) verdadero o falso sobre reglas y cuidado del cuerpo; 3) inventa un juego (nombre, participantes, materiales, reglas y cómo se gana); 4) dibuja una medalla deportiva. Papá te ayuda a entregarla.", []),
 ("ev-1201-matasinc3", "2026-12-01", "mat", "tarea", "Matemática: Actividad asincrónica N°3 – sucesiones, × 10/100/1 000 y multiplicaciones (vence martes 1/12, 23:59)",
  "Papá te imprime la hoja (1 hoja). Tiene 3 partes: 1) encontrar el patrón de 3 sucesiones y escribir el número que sigue; 2) completar 2 tablas de × 10, × 100 y × 1 000; 3) 4 multiplicaciones de 3 cifras por 2 cifras. Hazla tú solito y luego papá te ayuda a subir la foto a Teams.", ["m-patron", "m-mult10", "m-mult2c"]),
 ("ev-1201-lenasinc2", "2026-12-01", "len", "tarea", "Lengua: Actividad asincrónica #2 – el aviso clasificado (vence martes 1/12, 23:59)",
  "Papá te imprime la hoja (1 hoja). Lee el aviso «Se buscan voluntarios ante el Fenómeno de El Niño» y responde: el título o propósito del aviso, encierra el cuerpo del texto, qué provincias menciona y cómo podrías ayudar tú. Escribe con letra clara y revisa la ortografía (la Miss baja 0,10 por cada falta). Papá te ayuda a subir la foto.", []),
 ("ev-1201-fcasinc", "2026-12-01", "F. Cristiana", "tarea", "Formación Cristiana: Clase asincrónica – «La naturaleza nos habla de su Creador» (vence martes 1/12, 14:00)",
  "Mira el video del enlace de la tarea (cuidado de la naturaleza). Luego completa la ficha de 2 hojas: responde cómo puedes respetar y cuidar la naturaleza, dibuja y colorea un paisaje, escribe tu compromiso y encierra el sol (sí) o la tormenta (no). Vale 10 puntos. Papá te ayuda a subir las fotos.", []),
 ("ev-1201-matasinc2", "2026-12-01", "mat", "tarea", "Matemática: Actividad asincrónica N°2 – multiplicaciones de dos cifras (vence martes 1/12, 23:59)",
  "Papá te imprime la hoja (1 hoja). Resuelve las 6 multiplicaciones de 3 cifras por 2 cifras: primero por las unidades, luego por las decenas, y sumas las dos filas. Hazlas tú solito y luego papá te ayuda a subir la foto a Teams.", ["m-mult2c", "m-mult2"]),
 ("ev-1202-socsinc", "2026-12-02", "soc", "tarea", "Sociales: copiar en el cuaderno «¿En qué trabaja la gente de mi provincia?» (vence miércoles 2/12, 9:30)",
  "Copia en tu cuaderno el material de la clase sincrónica del jueves 26/11: los trabajos de la Costa, la Sierra, la Amazonía y Galápagos. Letra clara y ordenada. Papá te ayuda a subir la foto a Teams.", ["s-trabajoregiones", "s-ocupaciones"]),
 ("ev-1126-popquiz2", "2026-11-26", "ing", "leccion", "Language Arts: Pop Quiz #2 – Simple Past regular verbs (jueves 26/11, 7:00)",
  "Temas: escribir bien el pasado de los verbos regulares (reglas de -ed, -ied, doble consonante) y armar oraciones afirmativas y negativas. Repasa la hoja «Simple Past Regular verbs» (16 verbos).", ["e-pastreg", "e-unit7verbs"]),
 ("ev-1126-socasinc1", "2026-11-26", "soc", "tarea", "Sociales: Actividad asincrónica #1 – La gente de mi provincia y su trabajo (jueves 26/11, 8:30)",
  "Papá te imprime la hoja. Mira el video del enlace y completa el cuadro: 3 empleos que hay en todas las provincias del país y 3 empleos que solo hay en las provincias de tu región natural. Luego pégala en el cuaderno.", ["s-ocupaciones"]),
 ("ev-1126-lenavisos", "2026-11-26", "len", "tarea", "Lengua: pegar en el cuaderno la hoja de ejemplos de anuncios clasificados",
  "Papá te imprime la hoja de ejemplos de anuncios clasificados (Teams, Lengua → 2 RECURSOS). Pégala en tu cuaderno de Lengua. La Miss no puso fecha: llévala lo antes posible.", []),
 ("ev-1127-efiasinc", "2026-11-27", "Ed. Física", "tarea", "Ed. Física: Clase asincrónica – Ficha #1, sopa de letras (vence viernes 27/11, 23:59)",
  "En la Ficha pedagógica #1 (Word, en Teams → Tareas → CLASES ASINCRONICA → Mi trabajo) busca las 10 palabras de juegos populares y tradicionales: escondidas, cuerda, canicas, yoyo, rayuela, ensacado, trompo, cometa, cogidas y quemados. Papá te ayuda a entregarla.", []),
 ("ev-1130-envoral", "2026-11-30", "env", "exposicion", "Env. Science: Oral Presentation Insumo I – video sobre el agua (lunes 30/11, 7:00)",
  "Graba un video corto (máximo 2 minutos) en inglés: cuándo usas el agua y cómo puedes ahorrarla. Usa lo del libro, página 78 (tu Homework #1). Puedes usar flashcards, mostrar el libro u objetos reales. Papá te ayuda a grabar y subir el video.", ["v-savewater", "v-weather"]),
 ("ev-1202-frtemps", "2026-12-02", "fr", "tarea", "Francés: Vocabulaire «Le temps» en Liveworksheets (vence miércoles 2/12, 23:59)",
  "Abre el enlace de Liveworksheets que está en la tarea de Teams, haz las actividades del clima en francés y toma una captura de la nota. Papá te ayuda a subirla. Vale 10 puntos. Antes repasa «Le temps».", ["f-temps"]),
 ("ev-1125-soctarea1", "2026-11-25", "soc", "tarea", "Sociales: Tarea #1 – Cambios en la población, en el CUADERNO (miércoles 25/11, 10:00)",
  "En tu cuaderno escribe el título «Cambios en la población». Escribe el nombre de 5 personas de tu entorno (familia, vecinos), la ocupación de cada una y en pocas palabras en qué consiste su trabajo. Letra clara, limpio y ordenado. No copies la rúbrica.", ["s-ocupaciones"]),
 ("ev-1119-popquiz", "2026-11-19", "ing", "leccion", "Language Arts: Pop Quiz #1 – Vocabulary Unit 7 (jueves 19/11, 7:00)",
  "Repasa las 12 palabras de la Unit 7: carry, dress up, drop, help, laugh, look for, paint my face, share, shout, show, wait y watch a movie. Tienes que reconocerlas en dibujos y usarlas en oraciones. Ejemplo: I share my cookies.", ["e-unit7verbs"]),
 ("ev-1119-hw3", "2026-11-19", "ing", "tarea", "Language Arts: Homework #3 – Wellness Book págs. 24 y 25 (jueves 19/11, 7:00)",
  "Resuelve las páginas 24 y 25 de tu Wellness Book y llévalo el jueves. Vale 10 puntos.", []),
 ("ev-1119-hw4", "2026-11-19", "ing", "tarea", "Language Arts: Homework #4 – Workbook pág. 94 (jueves 19/11, 7:00)",
  "Tema: vocabulario de la Unit 7. Resuelve la página 94 de tu Workbook. Te sirve también para el Pop Quiz.", ["e-unit7verbs"]),
 ("ev-1123-envhw1", "2026-11-23", "env", "tarea", "Env. Science: Homework #1 – Dry Weather, libro pág. 78 (lunes 23/11, 7:00)",
  "Página 78 del libro: haz la actividad 6. En la actividad 7 dibuja en un cartoncito pequeño cómo puedes ahorrar agua, explica en 2 líneas (en inglés) y pégalo en la página 78.", ["v-weather"]),
 ("ev-1124-word", "2026-11-24", "dig", "tarea", "Computación: trabajo navideño en Word con WordArt (revisión martes 24/11)",
  "En Word: borde de página navideño, una imagen navideña detrás del texto, tu nombre y curso, y un mensaje navideño con WordArt que ocupe toda la hoja. Papá lo imprime y lo llevas en un protector de hojas el martes 24/11. No se sube a Teams.", ["d-word"]),
 ("ev-1124-socti7", "2026-11-24", "soc", "tarea", "Sociales: Trabajo individual #7 – Cambios en la población (martes 24/11, 9:00)",
  "Papá te imprime la hoja del trabajo individual #7 (semana 30) y los anexos. Llévalos con tu nombre. El trabajo se hace en clase.", []),
 ("ev-1124-mat8", "2026-11-24", "mat", "tarea", "Tarea N°8 de Matemática (en hojas de carpeta, NO imprimir, martes 24/11, 12:30)",
  "Hazla en hojas de carpeta; después de la revisión se pega en el cuaderno. Hazla tú solo, con buena letra.", ["m-mult2", "m-mult10"]),
 ("ev-1124-lenpleno", "2026-11-24", "len", "tarea", "Lengua: tarea de refuerzo en PLENO Santillana (martes 24/11, 23:59)",
  "Haz las actividades de PLENO Santillana: Presaberes 1 (los gestos – contexto de teatro).", ["l-teatro"]),
 ("ev-1124-lenlec1", "2026-11-24", "len", "leccion", "Lección #1 de Lengua (martes 24/11)",
  "Temas: sílaba tónica y átona; rimas, coplas y amorfinos; análisis de rimas y coplas; cantidad de versos y rimas en cada una; el texto teatral.", ["l-rimas", "l-silaba", "l-teatro", "l-shakespeare"]),
 ("ev-1204-matlec1", "2026-12-04", "mat", "leccion", "Lección N°1 de Matemática (se cambió para el viernes 4/12)",
  "La Miss la cambió del viernes 27/11 al viernes 4/12. Temas: variables; tabla de frecuencia; seguro, posible e imposible; multiplicación por 10, 100 y 1 000; multiplicación por una y dos cifras; problemas de razonamiento. Repasa las tablas todos los días.", ["m-azar", "m-mult10", "m-mult2", "m-mult2c", "m-probmult"]),
 ("ev-1117-envweather", "2026-11-17", "env", "tarea", "Env. Science: «The weather in the place where you live» (vence martes 17/11, 7:00)",
  "Actividad de clase (10 puntos): dibuja y describe el tiempo del lugar donde vives (libro, página 74). Ejemplo: I live in Ecuador. The weather today is rainy. Repasa sunny, rainy, cloudy, windy, hot, cold y humid.", ["v-weather"]),
 ("ev-1119-mat7", "2026-11-19", "mat", "tarea", "Tarea N°7 de Matemática (en hojas de carpeta, NO imprimir, vence jueves 19/11, 13:30)",
  "Hazla en hojas de carpeta; después de la revisión se pega en el cuaderno. Tiene 3 partes: 28 productos de las tablas del 7, 8 y 9 (panal de abejas), 4 multiplicaciones de 3 cifras por 1 cifra con reagrupación y 2 problemas (datos, operación, pregunta y respuesta). Hazla tú solo, con buena letra.", ["m-mult2", "m-probmult", "m-mult"]),
 ("ev-1120-pleno", "2026-11-20", "mat", "tarea", "Matemática: nuevo refuerzo en PLENO (cierra viernes 20/11, 23:59)",
  "La Miss subió esta semana el nuevo refuerzo en la plataforma PLENO. Hazlo con calma y termínalo antes del viernes en la noche.", ["m-mult2", "m-propiedades"]),
 ("ev-1117-hw1num", "2026-11-17", "ing", "tarea", "Language Arts: Homework #1 Numbers (vence martes 17/11, 7:00)",
  "Abre los 2 enlaces de Wordwall que están en la tarea de Teams (Language Arts → 2. Homework), resuélvelos y toma una captura de cada uno al terminar. Papá te ayuda a subir las 2 capturas. Vale 10 puntos. Antes, repasa los números en inglés.", ["e-tens"]),
 ("ev-1119-hw2hl", "2026-11-19", "ing", "tarea", "Language Arts: Homework #2 Highlights (vence jueves 19/11, 7:00)",
  "Lee tus 2 libros de Highlights: «Charm the Fancy Horse» y «The Timid Rabbit». La Miss solo pide leerlos.", []),
 ("ev-1118-natcoed", "2026-11-18", "nat", "tarea", "Natural Science: COEDUCATIVES WORKSHEETS (llevar el miércoles 18/11, 7:30)",
  "Papá te imprime las hojas de trabajo del II parcial (tema Types of Energy). Llévalas en una carpeta o funda plástica a cada clase Coeducative: después de cada clase se pegan en el cuaderno. Tú repasa los 6 tipos de energía y las fuentes renovables y no renovables.", ["n-energy"]),
 ("ev-1112-len7", "2026-11-12", "len", "tarea", "Tarea #7 de Lengua: William Shakespeare (vence 23:59)",
  "Mira la imagen de la Miss sobre William Shakespeare. Copia las 5 preguntas en el cuaderno, respóndelas, toma una foto y súbela a Teams. Marca las tildes y cuida mayúsculas y puntos: la Miss baja 0,10 por cada falta.", ["l-shakespeare", "l-teatro"]),
 ("ev-1112-mat6", "2026-11-12", "mat", "tarea", "Tarea N°6 de Matemática (en hojas de carpeta, NO imprimir, vence 13:30)",
  "Hacerla en hojas de carpeta; cuando la califiquen, pegarla en el cuaderno. Tiene 3 partes: 12 multiplicaciones de 2 cifras por 1 cifra con reagrupación, 4 multiplicaciones de 3 cifras por 1 cifra usando la propiedad asociativa y 2 problemas de razonamiento (datos, operación y respuesta). Hazla tú solo, con buena letra y números claros.", ["m-mult2", "m-propiedades", "m-probmult"]),
 ("ev-1113-pleno", "2026-11-13", "mat", "tarea", "Matemática: actividades en PLENO (cierra el viernes 23:59)",
  "La profe pide hacer las actividades en la plataforma PLENO. Se cierra el viernes 13 a las 23:59.", ["m-mult2", "m-propiedades"]),
 ("ev-1030-natquiz", "2026-10-30", "nat", "leccion", "Natural Science: Pop Quiz «The Digestive System» (formulario en Teams, vence 8:00)",
  "Tarea publicada el 28/10 (10 puntos, 1 solo envío). Es un formulario en línea que cuenta como taller acumulativo: leer bien cada pregunta, usar la presentación de PowerPoint publicada con la tarea, revisar las respuestas antes de enviar y completarlo dentro de las 48 horas. Se responde en Teams.", ["n-digquiz", "n-digestion"]),
 ("ev-1030-natasinc", "2026-10-30", "nat", "tarea", "Natural Science: Asynchronous Activity (Wordwall, vence 7:59)",
  "Abrir el enlace de Wordwall que está en la tarea de Teams, resolverlo y subir la captura de pantalla a la tarea.", ["n-digestion"]),
 ("ev-1030-hl", "2026-10-30", "ing", "tarea", "Language Arts: Highlights «Spaghetti Catastrophe» (vence 7:00)",
  "Asynchronous Class Activity: leer el libro en la plataforma Highlights y resolver las actividades. Se revisa en la plataforma y cuenta para la nota de deberes (Homework).", []),
 ("ev-1103-hl", "2026-11-03", "ing", "tarea", "Language Arts: Highlights «The Case of the Missing Left Shoe»",
  "Segundo libro de la misma tarea: leerlo en Highlights y resolver las actividades hasta el martes 3 de noviembre.", []),
 ("ev-1104-fr7", "2026-11-04", "fr", "tarea", "Francés: Tache «Activité 7: Les destinations de vacances» (vence 7:00)",
  "Completar la actividad 7, enviar la foto a la tarea en Teams y presentarla la próxima semana. 10 puntos. Primer ejercicio: escuchar y unir a cada niño con su destino de vacaciones (Liveworksheets). La profe adjuntó la hoja por si no la tiene.", ["f-lieux"]),
 ("ev-1104-socasinc", "2026-11-04", "soc", "tarea", "Sociales: Actividad asincrónica de la semana 27 (imprimir, vence 10:00)",
  "Imprimir y desarrollar la actividad; luego pegarla en el cuaderno o archivarla en la carpeta. Tema: frutas autóctonas y saludables de cada región natural del Ecuador (Sierra, Costa, Amazonía), el trabajo de los agricultores y la feria saludable. 10 puntos.", []),
 ("ev-1029-matasinc", "2026-10-29", "mat", "tarea", "Matemática: Actividad asincrónica (multiplicar por una cifra, vence 23:59)",
  "Tarea publicada el 27/10: «Realizar la actividad y subirla en el tiempo establecido». Hoja de 10 puntos del segundo parcial: 10 multiplicaciones de 3 cifras por 1 cifra y ubicar los factores en forma vertical (C, D, U) antes de resolver. Se resuelve en la hoja y se sube la foto a Teams.", ["m-mult2"]),
 ("ev-1029-lenfisico", "2026-10-29", "len", "tarea", "Lengua: presentar en físico las 2 hojas de las actividades asincrónicas",
  "Las dos actividades asincrónicas del 27/10 (separar palabras en sílabas y escribir la sílaba tónica) ya están subidas a Teams, pero la Miss pide presentar las hojas en físico para su revisión. No dice fecha: llevarlas a la próxima clase de Lengua.", ["l-silaba"]),
 ("ev-1030-batido", "2026-10-30", "len", "otro", "Proyecto «Sabores»: práctica de los batidos (enviar ingredientes para 1 batido de 1 litro)",
  "Comunicado de la Miss Andrea del 29/10: el viernes 30/10 practican los batidos en clase. Hay que enviar la cantidad de ingredientes necesaria para hacer 1 batido (1 litro). Thiago está en el Grupo 2, «Batido de frutilla» (leche, frutilla, azúcar; el grupo también usa vasos, colador y licuadora). Anotar el precio por unidad de cada producto: sirve para calcular el costo en Matemática.", ["l-anuncio"]),
 ("ev-1106-proyecto", "2026-11-06", "len", "exposicion", "Proyecto «Sabores»: presentación final (nota de Lengua, Matemática y Sociales)",
  "OJO, la fecha no está clara: la Miss Andrea escribió el 29/10 que pasa al viernes 6 de noviembre, pero el comunicado general de las docentes de Español del 30/10 dice miércoles 4 de noviembre. Estar listo desde el miércoles 4. Visitan compañeros de 2 salones con sus docentes y autoridades. Nota individual de las 3 materias (cuenta como lección acumulativa del 1er parcial del 2do quimestre). Matemática (10): registro de ingredientes, costo de cada fruta, organización, explicación, costo total, comparar precios y sumar sin errores. Sociales (10): ubicar las frutas en el mapa por región, origen de los alimentos, identidad cultural, valorar al agricultor y exposición. Lengua: anuncio con nombre, eslogan, imagen y texto (la rúbrica de Lengua aún no está en Teams). Hablar con naturalidad, no de memoria.", ["m-sabores", "s-sabores", "l-sabores", "l-anuncio"]),
 ("ev-1104-rubsoc", "2026-11-04", "soc", "tarea", "Sociales: llevar impresa la rúbrica del proyecto con el nombre (vence 12:00)",
  "Tarea «RÚBRICA_FERIA POSTRES SALUDABLES»: «Traer para el próximo miércoles la rúbrica con su respectivo nombre». Son 5 criterios de 2 puntos: mapa, origen de los alimentos, identidad cultural, trabajo agrícola y exposición.", ["s-sabores"]),
 ("ev-1105-rubmat", "2026-11-05", "mat", "tarea", "Matemática: llevar impresa la rúbrica del proyecto (vence 13:30)",
  "Tarea «RUBRICA A EVALUAR»: «Traer la rúbrica impresa para evaluar el trabajo del proyecto interdisciplinario. Tomar en cuenta los aspectos a calificar». 7 aspectos, 10 puntos.", ["m-sabores"]),
 ("ev-1105-laws", "2026-11-05", "ing", "examen", "Language Arts: Cumulative Workshop en clase (llevarlo impreso)",
  "Miss Sheyla: imprimir el Cumulative Workshop para el jueves 5 y hacerlo en clase (10 puntos). Repasar con libros, cuaderno y la plataforma Navio. Temas: vocabulario con imágenes, there was / there were, leer un texto y decir True o False, ordenar oraciones con was / were y escribir bien los números (30, 50, 60, 100).", ["e-therewas", "e-tens", "e-waswere"]),
 ("ev-1105-navio", "2026-11-05", "ing", "tarea", "Language Arts: practicar Unit 5 y 6 en Navio (sin fecha)",
  "Publicado el 30/10 en «3. Class Resources»: «Please solve Unit #5 and 6 from Navio Platform to practise for your Pop Workshop Quiz!». No tiene fecha: conviene hacerlo antes del jueves 5.", ["e-therewas", "e-waswere"]),
 ("ev-1030-word", "2026-10-30", "dig", "tarea", "Computación: escribir en Word la lectura «El gato Manolo» y subirla a Teams",
  "Actividad en clases del 27/10 (Miss Jennifer, canal «Actividad en Clases» de Entorno Digital). Copiar en Word la lectura de la imagen: letra tamaño 16, el título centrado y de color rojo, cualquier tipo de letra para el texto, poner una imagen bajada de internet y un borde a la página. Subir el archivo como comentario en esa misma publicación. La profe no puso fecha exacta: dice «en el transcurso del día o la semana», pero todos deben subirlo.", ["d-word"]),
 ("ev-1026-proyecto", "2026-10-26", "len", "otro", "Semana del proyecto interdisciplinario «Sabores que forman parte de nuestra cultura» (26 al 30/10)",
  "Integra Lengua, Matemática y Sociales. Practican en grupos durante las clases y al final hay una exposición interna para compañeros y docentes. Repasar: anuncio publicitario (eslogan, adjetivos llamativos), precios y costos.", ["l-anuncio"]),
 ("ev-1027-mat5", "2026-10-27", "mat", "tarea", "Matemática: Tarea N°5 (en la carpeta, NO imprimir, vence 12:30)",
  "La profe la volvió a subir el 22/10 porque la pregunta 2 tenía un error. Se recibe el martes en clase. Temas: posibilidades al lanzar dos monedas, seguro / posible / imposible con un dado y tabla de frecuencia (conteo con rayitas).", ["m-azar"]),
 ("ev-1027-hl", "2026-10-27", "ing", "tarea", "Language Arts: Highlights Books (plataforma Highlights, vence 23:59)",
  "Leer en la plataforma Highlights los libros «When Cat and Rat Were Friends» y «Omar and the Camel».", []),
 ("ev-1026-lt5", "2026-10-26", "len", "tarea", "Lengua: Tarea #5 Sílaba tónica (vence 23:59)",
  "Copiar en el cuaderno, resolver las actividades, tomar foto y subirla a Teams.", ["l-silaba"]),
 ("ev-1020-dig", "2026-10-20", "dig", "leccion", "Computación: fichas de iconos de Word y lección",
  "Publicado el 13/10: fichas de cartulina de 10 × 5 cm, adelante el icono y atrás el nombre (cursiva, subrayado, tachado, subíndice, superíndice, resaltado, color, tamaño y tipo de letra, alinear izquierda, centrar, derecha, justificar). Presentar y dar lección «el próximo martes».", ["d-iconos"]),
 ("ev-1028-fr", "2026-10-28", "fr", "tarea", "Francés: Tache «Dossier: Activité 4» (presentar en la próxima clase, vence 7:00)",
  "Completar la actividad 4 en la carpeta (dossier) y presentarla en la próxima clase. La pregunta 1 se hace en clase. Tema: «Quel temps fait-il ?» (el clima): verdadero o falso con el mapa de Francia, qué tiempo hace cada día y qué tiempo hay según los dibujos. 10 puntos.", ["f-temps", "f-jours"]),
 ("ev-1021-nat", "2026-10-21", "nat", "tarea", "Natural Science: Worksheet 6 «The Digestion» (llevar impresa a la Coeducative Class, 7:00)",
  "Tarea «Coeducative Class»: imprimir la hoja «4TH NAT SCIENCE HUMAN BODY WORKSHEET 1ST PART-6» y llevarla. Tema: the digestion (el viaje de la comida y sus etapas).", ["n-digestion"]),
 ("ev-1021-socti5", "2026-10-21", "soc", "leccion", "Sociales: Trabajo individual N°5 «El turismo es superimportante» (llevar impreso, 8:00)",
  "Tarea «RECURSOS_SEMANA # 26»: llevar impresos el Trabajo individual N°5 y los anexos, con nombre y apellido. Tipos de turismo, verdadero o falso, Quito y Cuenca Patrimonio Cultural de la Humanidad.", ["s-turismo"]),
 ("ev-1026-pleno", "2026-10-26", "mat", "tarea", "Matemática: Actividad de refuerzo en PLENO (plataforma Santillana)",
  "Hacer la actividad en la plataforma Santillana. Se cierra el lunes 26 de octubre a las 23:59.", []),
 ("ev-1019-proyecto", "2026-10-19", "len", "otro", "Semana del proyecto interdisciplinario (Lengua, Matemática y Sociales)",
  "La Miss de Lengua avisó el 15/10 que esta semana harán un proyecto en grupos, pero con nota individual. Cuenta como la lección acumulativa del I parcial del II quimestre en las 3 materias. No publicaron el día exacto. Materiales: marcadores gruesos, lápices de colores, imágenes de productos agrícolas de las 4 regiones del Ecuador, tijeras y gomero. Comunicado del 22/10 (Sociales): se llama «Sabores que forman parte de nuestra cultura». Cada niño diseña, calcula y hace la publicidad de un producto saludable (un waffle o un snack nutritivo). Lengua: texto publicitario, adjetivos llamativos, eslogan, nombre de la marca y mensaje para el afiche. Sociales: origen de los ingredientes (frutas locales, maíz, quinua) y la comida de cada región. Matemática: porciones, figuras geométricas en los empaques, precios y encuestas sencillas.", []),
 ("ev-1020-env2", "2026-10-20", "env", "tarea", "Env. Science: Homework #2 Magnetics (Wordwall)",
  "Abrir el enlace de Wordwall que está en la tarea de Teams, resolverlo y publicar el puntaje en la tarea. Vence el martes 20 a las 7:00.", ["v-magnets"]),
 ("ev-1020-env1", "2026-10-20", "env", "tarea", "Env. Science: Homework #1 Forces: Push and Pull (Wordwall)",
  "Abrir el enlace de Wordwall que está en la tarea de Teams, resolverlo y publicar el puntaje en la tarea. 10 puntos. Vence el martes 20 a las 7:30.", ["v-forces"]),
 ("ev-1015-hw5", "2026-10-15", "ing", "tarea", "Language Arts: Homework #5 Listening (llevar la hoja impresa)",
  "Imprimir la hoja, escuchar los audios 5.1 y 5.2, resolverla y llevarla a clase. Cuenta como actividad de recuperación (pág. 66 del workbook). Vence el jueves 15 a las 7:00.", []),
 ("ev-1015-lt4", "2026-10-15", "len", "tarea", "Lengua: Tarea #4 (libro págs. 118, 119 y 120)",
  "Realizar las actividades del libro, tomar foto y subirla a Teams. Vence el jueves 15 a las 23:59.", []),
 ("ev-1014-ws4", "2026-10-14", "nat", "tarea", "Natural Science: Worksheet #4 (llevar impresa)",
  "«Please print the following page and bring it to class». Vencía el miércoles 14 a las 7:00.", []),
 ("ev-1014-socti4", "2026-10-14", "soc", "leccion", "Trabajo individual N°4 de Sociales (en clase)",
  "Tarea «Recursos»: llevar impresos el Trabajo individual N°4 y el anexo de la semana 25 con nombre y apellido, más goma en barra y tijeras. Temas: tradiciones, lugares y personajes emblemáticos de las provincias.", ["s-tradiciones"]),
 ("ev-1013-len", "2026-10-13", "len", "leccion", "Lección #2 de Lengua",
  "Temas (canal 5. EVALUACIONES): anuncio publicitario (concepto, elementos y ejemplos), el verbo y los tiempos verbales, y conjugar verbos con los pronombres personales. Ojo con las tildes.", ["l-anuncio", "l-verbo", "l-conjugacion", "l-pronombres"]),
 ("ev-1013-lt2", "2026-10-13", "len", "tarea", "Lengua: Tarea #2 El anuncio publicitario (libro págs. 112-113)",
  "La pág. 112 se hizo en clase; completar lo que falte. Vence el martes 13 a las 23:59.", ["l-anuncio"]),
 ("ev-1013-lt3", "2026-10-13", "len", "tarea", "Lengua: Tarea #3 El verbo y sus tiempos (en el cuaderno)",
  "Copiar los ejercicios en el cuaderno, resolverlos, tomar foto y subirla a Teams. Pronombres, verbos en presente y conjugación en pasado y futuro, con tildes. Vence el martes 13 a las 23:59.", ["l-conjugacion", "l-verbo", "l-pronombres"]),
 ("ev-1014-fr", "2026-10-14", "fr", "tarea", "Francés: Tache 1 (activité 1, pages 1-2)",
  "Completar la actividad 1, páginas 1 y 2 (la hoja está en su carpeta, tema «Mes vacances») y presentarla en la próxima clase. Vence el miércoles 14 a las 7:00.", ["f-lieux", "f-temps"]),
 ("ev-1014-soc", "2026-10-14", "soc", "tarea", "Tarea de Sociales: autoridades de la provincia (imprimir y pegar en el cuaderno)",
  "Mapa de autoridades provinciales (elegidas por votación y la que nombra el presidente), 3 responsabilidades, crucigrama de ciudades y recortar y pegar la bandera y el escudo de la provincia que más te gusta. Vence el miércoles 14 a las 8:30.", ["s-autoridades", "s-provincias"]),
 ("ev-1014-mat", "2026-10-14", "mat", "tarea", "Tarea N°4 de Matemática (en hojas de carpeta, NO imprimir)",
  "Completar productos de las tablas, propiedad asociativa, propiedad distributiva, 4 multiplicaciones de 3 cifras por 1 cifra y 2 problemas (datos, operación y respuesta). Con nombre y paralelo, buena letra y números claros. Ojo: la profe escribió que se recibe el miércoles 14 en clase, pero Teams dice jueves 15 a las 13:30. Tenerla lista el miércoles.", ["m-mult2", "m-propiedades", "m-probmult", "m-mult"]),
 ("ev-1016-pleno", "2026-10-16", "mat", "tarea", "Matemática: actividad en PLENO",
  "La profe pide enviar la actividad en PLENO hasta el viernes 16/10.", []),
 ("ev-1016-mat", "2026-10-16", "mat", "leccion", "Lección semanal N°2 de Matemática",
  "Temas: la multiplicación (concepto y términos), propiedades de la multiplicación (concepto y ejercicios), problemas de razonamiento y TABLAS DE MULTIPLICAR.", ["m-mult", "m-propiedades", "m-probmult", "m-mult2"]),
 ("ev-1008-soc", "2026-10-08", "soc", "tarea", "Sociales: llevar los anexos «Símbolos y autoridades de mi provincia» y el Trabajo individual",
  "Tarea «Recursos»: «Traer para mañana los siguientes archivos». Vencía el jueves 8 a las 8:00.", ["s-autoridades"]),
 ("ev-1006-stem", "2026-10-06", "nat", "otro", "AquaMisión: ¡Que no se hunda! (School Projects)",
  "Proyecto STEM: construir en grupo un barquito que flote y lleve carga. Llevar papel aluminio, unidades de carga iguales (monedas, pompones o fichas), una hoja, lápiz y algo de color verde.", []),
 ("ev-1007-soc", "2026-10-07", "soc", "leccion", "Lección #1 de Sociales (9:30)",
  "Temas: «Muchas provincias juntas hacen nuestro país» y «¿Cómo se llaman las provincias del Ecuador?». La profe pide estudiar el Trabajo individual y la Tarea #1.", ["s-nombres", "s-provincias"]),
 ("ev-1007-nat", "2026-10-07", "nat", "tarea", "Natural Science: llevar impresa la hoja «Human Body Worksheet 1st part»",
  "Tarea «Coeducation» de Miss Sheyla: «Please bring the following worksheet!». Vence el miércoles 7 a las 7:30.", []),
 ("ev-1008-mat", "2026-10-08", "mat", "tarea", "Tarea N°3 de Matemática (en hojas de carpeta, NO imprimir)",
  "Propiedad conmutativa, asociativa y distributiva; multiplicaciones por una cifra (como 22 × 3) y 2 problemas. Se entrega en la hora de clase, el jueves 8. Debe hacerla él solo, con buena letra y números claros.", ["m-propiedades", "m-mult2", "m-probmult"]),
 ("ev-1008-hw3", "2026-10-08", "ing", "tarea", "Homework #3: Wellness Book pág. 14", "Language Arts. Vence el jueves 8 a las 7:00.", []),
 ("ev-1008-hw4", "2026-10-08", "ing", "tarea", "Homework #4: Highlights (libros #9 y #10)", "Leer en la plataforma Highlights: «The Ghost Room» y «Ray's Rough Day». Vence el jueves 8 a las 7:00.", []),
 ("ev-0928-oral", "2026-09-28", "ing", "exposicion", "Oral presentation: My Garden Animal",
  "Llevar plastilina de colores. Modelar un animal del jardín y decir 5 frases (This is… It is… It has… It can… It lives in…). 10 puntos.", ["e-garden"]),
 ("ev-0930-soc", "2026-09-30", "soc", "tarea", "Trabajo individual N°2 de Sociales (en clase)",
  "Llevar en la carpeta los anexos «¿Cómo se llaman las provincias?». Temas: origen del nombre de las provincias, apodos de Quito, Ambato, Portoviejo y Machala, provincias con nombres de ríos y de volcanes.", ["s-nombres", "s-provincias"]),
 ("ev-0930-nat", "2026-09-30", "nat", "tarea", "Human Body worksheet (llevarla impresa)",
  "Hoja del esqueleto: nombres de los huesos (skull, sternum, rib, vertebra, humerus, radius, ulna, pelvis, femur, patella, tibia, fibula) y verdadero o falso.", ["n-skeleton"]),
 ("ev-0930-spell", "2026-09-30", "ing", "otro", "Spelling Bee (sin nota)",
  "Te pedirán deletrear una palabra de la lista de 200 palabras (4th Grade Spelling Bee Study List).", ["e-spelling"]),
 ("ev-0929-len", "2026-09-29", "len", "leccion", "Lección #1 de Lengua",
  "Temas de la lección (canal 5. EVALUACIONES): el catálogo y sus características, juego de roles y pronombres personales. Pronombres aún no se vio en clase: repasarlo en casa.", ["l-catalogo", "l-roles", "l-pronombres"]),
 ("ev-1001-quiz", "2026-10-01", "ing", "leccion", "Written Quiz de Language Arts",
  "Unit 5: 12 animales (ant, bat, bee, beetle, butterfly, frog, hedgehog, lizard, owl, rabbit, snail, spider), can jump / can fly / doesn't have legs, y was / were / wasn't / weren't.", ["e-garden", "e-waswere", "e-instrucciones"]),
 ("ev-1001-mat", "2026-10-01", "mat", "tarea", "Tarea N°2 de Matemática (en hojas de carpeta)",
  "Multiplicación: completar espacios, relacionar cada multiplicación con su resultado, grupos iguales, factor que falta y problemas (datos, operación, respuesta). Se entrega en la hora clase.", ["m-mult", "m-probmult"]),
 ("ev-1002-mat", "2026-10-02", "mat", "leccion", "Lección semanal N°1 de Matemática",
  "La multiplicación (concepto, términos, suma abreviada), graficar monedas según su valor, problemas de razonamiento.", ["m-mult", "m-monedas", "m-probmult"]),
]
PRIO = {"ev-1217-mattarea10": 1, "ev-1217-lentarea10": 2, "ev-1208-matacum": 1, "ev-1208-fvbaile": 2, "ev-1202-socti9": 1, "ev-1202-matasinc4": 2, "ev-1202-socsinc": 3, "ev-1202-frtemps": 4, "ev-1203-lapopquiz": 1, "ev-1203-lentarea9": 2, "ev-1201-matasinc3": 1, "ev-1201-lenasinc2": 2, "ev-1201-fcasinc": 3, "ev-1201-matasinc2": 4, "ev-1126-popquiz2": 1, "ev-1126-socasinc1": 2, "ev-1126-lenavisos": 3, "ev-1119-popquiz": 1, "ev-1119-hw3": 2, "ev-1119-hw4": 3, "ev-1119-mat7": 4, "ev-1124-lenlec1": 1, "ev-1124-socti7": 2, "ev-1124-mat8": 3, "ev-1124-word": 4, "ev-1124-lenpleno": 5, "ev-1125-soctarea1": 1, "ev-1117-hw1num": 1, "ev-1119-hw2hl": 1, "ev-1118-natcoed": 1, "ev-1112-mat6": 1, "ev-1112-len7": 2, "ev-1113-pleno": 2, "ev-1104-rubsoc": 1, "ev-1105-laws": 1, "ev-1105-rubmat": 2, "ev-1105-navio": 3, "ev-1106-proyecto": 1, "ev-1030-natquiz": 1, "ev-1030-natasinc": 2, "ev-1030-hl": 3, "ev-1104-fr7": 1, "ev-1104-socasinc": 2, "ev-1030-word": 4, "ev-1030-batido": 5, "ev-1029-matasinc": 1, "ev-1029-lenfisico": 2, "ev-1027-mat5": 1, "ev-1027-hl": 2, "ev-1028-fr": 1, "ev-1021-nat": 1, "ev-1021-socti5": 2, "ev-1020-env2": 1, "ev-1020-env1": 2, "ev-1015-hw5": 1, "ev-1015-lt4": 2, "ev-1014-socti4": 1, "ev-1013-len": 1, "ev-1013-lt3": 2, "ev-1013-lt2": 3, "ev-1014-soc": 1, "ev-1014-fr": 2, "ev-1014-mat": 3, "ev-1016-mat": 1, "ev-1016-pleno": 2, "ev-1008-mat": 1, "ev-1008-hw3": 2, "ev-1008-hw4": 3, "ev-0930-soc": 1, "ev-0930-nat": 2, "ev-0930-spell": 3, "ev-1001-quiz": 1, "ev-1001-mat": 2}
for eid, d, s, k, title, detail, tops in events:
    doc = {"date": d, "subject": s, "kind": k, "title": title, "detail": detail, "topics": tops, "done": d <= "2026-12-21" or eid in ("ev-1202-socti9", "ev-1202-socsinc", "ev-1201-matasinc3", "ev-1201-lenasinc2", "ev-1201-fcasinc", "ev-1201-matasinc2") or eid in ("ev-1117-hw1num", "ev-1119-hw2hl", "ev-1119-popquiz", "ev-1119-hw3", "ev-1119-hw4", "ev-1119-mat7", "ev-1118-natcoed", "ev-1020-env1", "ev-1020-env2", "ev-1029-matasinc", "ev-1030-natquiz", "ev-1104-fr7", "ev-1104-socasinc"), "prio": PRIO.get(eid, 5)}
    if "e-spelling" in tops: doc["spell"] = True
    put("events", eid, doc)

# Datos privados (pendientes de papás, notas, horario, registro): NO van en el repositorio público.
# Viven en private.json (copia en Google Drive). Si no existe, se genera sin ellos.
PRIV = os.path.join(os.path.dirname(__file__), "private.json")
if os.path.exists(PRIV):
    priv = json.load(open(PRIV, encoding="utf-8"))
    for tid, doc in priv.get("todos", {}).items():
        put("todos", tid, doc)
    for k, doc in priv.get("meta", {}).items():
        put("meta", k, doc)
else:
    import datetime
    put("meta", "info", {"lastUpdate": datetime.date.today().isoformat(), "note": "", "log": []})

json.dump(writes, open(os.path.join(os.path.dirname(__file__), "writes.json"), "w"), ensure_ascii=False, indent=0)
print(len(writes), "writes;", order, "topics")
