"""Pruebas del servicio compartido, sin modificar los datos originales."""
from pathlib import Path
import sys
from io import BytesIO
import pandas as pd
from pandas.testing import assert_frame_equal, assert_series_equal
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'app'))
from servicios.datos import RUTA_GOLD, cargar_gold, reconstruir_historico
from servicios.predicciones import predecir_global
from servicios.estado_datos import preparar_datos, seleccionar_prevision, seleccion_valida


def main():
    contenido = RUTA_GOLD.read_bytes()
    historico, global_ = preparar_datos(contenido)
    original = reconstruir_historico(cargar_gold())
    assert_frame_equal(historico, original)
    assert_frame_equal(global_, predecir_global(original))
    for i, fila in global_.iterrows():
        assert_series_equal(seleccionar_prevision(global_, fila.part_code), fila)
    assert seleccion_valida('B', ['A', 'B']) == 'B'
    assert seleccion_valida('X', ['A', 'B']) == 'A'
    for invalido in (b'', b'columna\n1\n'):
        try:
            preparar_datos(invalido)
        except ValueError:
            pass
        else:
            raise AssertionError('Se aceptaron datos inválidos.')
    gold = pd.read_csv(BytesIO(contenido))
    gold.loc[0, 'lag_1_units'] = -1
    try:
        preparar_datos(gold.to_csv(index=False).encode())
    except ValueError:
        pass
    else:
        raise AssertionError('Se aceptó un consumo negativo.')
    # Cambio coherente en todas las observaciones del repuesto: nueva instantánea.
    gold = pd.read_csv(BytesIO(contenido))
    mascara = gold.part_code.eq(global_.part_code.iloc[0])
    for campo in ['lag_1_units','lag_2_units','lag_3_units','rolling_3_units','target_next_month_units']:
        gold.loc[mascara, campo] += 1
    _, nueva = preparar_datos(gold.to_csv(index=False).encode())
    assert abs(nueva.prediccion.iloc[0] - global_.prediccion.iloc[0] - 1) < 1e-9
    assert RUTA_GOLD.read_bytes() == contenido
    print(f'{len(global_)} previsiones idénticas; {len(historico)} registros históricos.')
    print('Selecciones, datos inválidos y cambio de contenido: correctos.')


if __name__ == '__main__':
    main()
