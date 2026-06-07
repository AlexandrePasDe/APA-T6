import re

def normalizaHoras(ficText, ficNorm):

    def convertir(match):
        texto = match.group(0)

        # 18:5
        m = re.match(r'^(\d{1,2}):(\d{1,2})$', texto)
        if m:
            h, mi = int(m.group(1)), int(m.group(2))
            if mi <= 59:
                return f"{h:02d}:{mi:02d}"
            return texto

        # 8h27m
        m = re.match(r'^(\d{1,2})h(\d{1,2})m$', texto)
        if m:
            h, mi = int(m.group(1)), int(m.group(2))
            if mi <= 59:
                return f"{h:02d}:{mi:02d}"
            return texto

        # 8h
        m = re.match(r'^(\d{1,2})h$', texto)
        if m:
            h = int(m.group(1))
            return f"{h:02d}:00"

        return texto

    with open(ficText, encoding="utf-8") as f:
        text = f.read()

    patron = r'\d{1,2}:\d{1,2}|\d{1,2}h\d{1,2}m|\d{1,2}h'

    resultado = re.sub(patron, convertir, text)

    with open(ficNorm, "w", encoding="utf-8") as f:
        f.write(resultado)
