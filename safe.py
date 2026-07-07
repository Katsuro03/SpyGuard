import sys
import json
from loguru import logger
from androguard.core.apk import APK

# Elimina todos los mensajes de loguru (el nuevo motor de Androguard)
logger.remove()

def extraer_datos_apk(ruta_apk):
    try:
        apk = APK(ruta_apk)
        
        nombre_paquete = apk.get_package()
        version = apk.get_androidversion_name()
        permisos = apk.get_permissions()
        
        datos_extraidos = {
            "paquete": nombre_paquete,
            "version": version,
            "total_permisos": len(permisos),
            "permisos": permisos
        }
        
        return datos_extraidos

    except Exception as e:
        return {"error": str(e)}

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(json.dumps({"error": "Falta la ruta del archivo APK"}))
        sys.exit(1)
        
    ruta_archivo = sys.argv[1]
    resultado = extraer_datos_apk(ruta_archivo)
    
    if resultado:
        print(json.dumps(resultado, indent=4))