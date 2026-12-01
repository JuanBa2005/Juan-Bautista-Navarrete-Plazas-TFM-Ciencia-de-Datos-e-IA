"""Ejecuta regresiones UX y registra evidencia técnica sin alterar datos."""
from pathlib import Path
from datetime import datetime, timezone
from importlib.metadata import version, PackageNotFoundError
import hashlib
import json
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[2]
SCRIPTS = ('comprobar_motor_predictivo.py', 'comprobar_vista_global.py',
           'comprobar_vista_individual.py', 'comprobar_consolidacion_ux.py')
GOLD = ROOT / 'datos/processed/gold_consumo_mensual_repuestos.csv'

def huella():
    return hashlib.sha256(GOLD.read_bytes()).hexdigest() if GOLD.is_file() else None

def main():
    antes = huella()
    resultados = []
    for nombre in SCRIPTS:
        comando = [sys.executable, str(ROOT / 'scripts/etapa_4' / nombre)]
        try:
            p = subprocess.run(comando, cwd=ROOT, capture_output=True, text=True, errors='replace', timeout=180)
            resultado = dict(script=nombre, aprobado=p.returncode == 0, codigo=p.returncode,
                             salida=p.stdout, error=p.stderr)
        except (OSError, subprocess.TimeoutExpired) as e:
            resultado = dict(script=nombre, aprobado=False, error=type(e).__name__)
        resultados.append(resultado)
        print(f"{nombre}: {'APTO' if resultado['aprobado'] else 'FALLO'}")
    despues = huella()
    deps = {}
    for nombre in ('pandas','streamlit','altair'):
        try: deps[nombre] = version(nombre)
        except PackageNotFoundError: deps[nombre] = None
    aprobado = antes is not None and antes == despues and all(r['aprobado'] for r in resultados)
    informe = dict(fecha_utc=datetime.now(timezone.utc).isoformat(), python=sys.version.split()[0],
                   dependencias=deps, gold_sha256_antes=antes, gold_sha256_despues=despues,
                   regresion_aprobada=aprobado, pruebas=resultados,
                   alcance='Solo regresión de servicios; no certifica interfaz ni usabilidad.')
    destino = ROOT / 'pruebas/ux/resultado_regresion.json'
    destino.parent.mkdir(parents=True, exist_ok=True)
    destino.write_text(json.dumps(informe, ensure_ascii=False, indent=2), encoding='utf-8')
    print('Informe:', destino.relative_to(ROOT))
    print('Regresión:', 'APTA' if aprobado else 'NO APTA')
    return 0 if aprobado else 1

if __name__ == '__main__':
    sys.exit(main())
