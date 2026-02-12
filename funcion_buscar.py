import yaml

palabras_clave = ['pqr', 'demanda', 'tutela']

tutela = []
pqr = []
demanda = []
correos_no = []

def buscar_en_texto(texto):
    texto = texto.lower()
    for palabra in palabras_clave:
        if palabra in texto:
            return palabra
    return None

try:
    with open('correos.yaml', 'r', encoding='utf-8') as file:
        correos = yaml.safe_load(file)

    if 'correos' not in correos:
        print("Error: No se encontraron correos en el archivo YAML.")
    else:
        for correo in correos['correos']:
            id_correo = correo.get('id')
            palabra_encontrada = None



            for adjunto in correo.get('attachments', []):
                nombre_archivo = adjunto.get('filename', '')
                palabra_encontrada = buscar_en_texto(nombre_archivo)
                if palabra_encontrada:
                    break 
                if not palabra_encontrada:
                 asunto = correo.get('subjet','')
                 palabra_encontrada=buscar_en_texto(asunto)
                 if palabra_encontrada:
                     break     
            if not palabra_encontrada:
                cuerpo_mensaje = correo.get('body', '')
                palabra_encontrada = buscar_en_texto(cuerpo_mensaje)

            if palabra_encontrada == "pqr":
                pqr.append(id_correo)
            elif palabra_encontrada == "demanda":
                demanda.append(id_correo)
            elif palabra_encontrada == "tutela":
                tutela.append(id_correo)
            else:
                correos_no.append(id_correo)

except Exception as e:
    print(f"Error al leer el archivo .yaml: {e}")

print("Modulo PQR id:", pqr)
print("Modulo Demanda id:", demanda)
print("Modulo Tutela id:", tutela)
print("Correos sin palabra clave id:", correos_no)
