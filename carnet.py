from io import BytesIO

from PIL import Image, ImageDraw, ImageFont, ImageOps


ANCHO, ALTO = 400, 600


def fuente(tamano):
    try:
        return ImageFont.truetype("DejaVuSans.ttf", tamano)
    except OSError:
        return ImageFont.load_default()


def generar_carnet(foto, nombre, cargo, empleado_id, color):
    carnet = Image.new("RGB", (ANCHO, ALTO), "white")
    dibujo = ImageDraw.Draw(carnet)
    dibujo.rectangle((0, 0, ANCHO, 180), fill=color)

    original = Image.open(foto).convert("RGB")
    perfil = ImageOps.fit(original, (180, 180), method=Image.Resampling.LANCZOS)
    mascara = Image.new("L", (180, 180), 0)
    ImageDraw.Draw(mascara).ellipse((0, 0, 179, 179), fill=255)
    carnet.paste(perfil, (110, 90), mascara)

    dibujo.text((ANCHO / 2, 310), nombre.upper(), font=fuente(30), fill="black", anchor="mm")
    dibujo.text((ANCHO / 2, 355), cargo, font=fuente(18), fill="#555555", anchor="mm")
    dibujo.line((120, 390, 280, 390), fill=color, width=3)
    dibujo.text((ANCHO / 2, 425), f"ID: {empleado_id}", font=fuente(16), fill="black", anchor="mm")
    dibujo.rectangle((0, ALTO - 60, ANCHO, ALTO), fill="#f8f9fa")
    dibujo.text((ANCHO / 2, ALTO - 30), "PROPIEDAD PRIVADA - USO INTERNO",
                font=fuente(11), fill="#8a8a8a", anchor="mm")

    salida = BytesIO()
    carnet.save(salida, format="PNG")
    salida.seek(0)
    return salida

