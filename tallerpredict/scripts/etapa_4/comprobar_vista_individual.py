"""Pruebas de la lógica individual sobre la muestra del TFM."""
from pathlib import Path
import sys
from io import BytesIO
import math
import pandas as pd
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'app'))
from servicios.datos import cargar_gold, reconstruir_historico
from servicios.predicciones import predecir_global, predecir_individual, obtener_historico
from servicios.vista_individual import preparar_serie, exportar_individual


def main():
    historico = reconstruir_historico(cargar_gold())
    global_ = predecir_global(historico)
    assert len(global_) == 80
    for _, fila in global_.iterrows():
        codigo = fila['part_code']
        individual = predecir_individual(historico, codigo)
        pd.testing.assert_series_equal(fila, individual)
        serie = obtener_historico(historico, codigo)
        assert len(serie) == 36
        assert individual['mes_prediccion'] == pd.Timestamp('2024-01-01')
        assert math.isclose(individual['prediccion'], serie['consumo'].tail(3).mean())
        for meses in (6, 12, 24, None):
            tabla = preparar_serie(serie, individual, meses)
            assert len(tabla) == (meses or 36) + 1
            assert tabla['tipo'].iloc[-1] == 'Previsión'
            assert tabla['tipo'].iloc[:-1].eq('Observado').all()
            assert tabla['month_date'].is_monotonic_increasing
            assert tabla['month_date'].iloc[-1] == individual['mes_prediccion']
        csv = pd.read_csv(BytesIO(exportar_individual(serie, individual)), sep=';', decimal=',', encoding='utf-8-sig')
        assert len(csv) == 37
        assert csv['codigo'].eq(codigo).all()
        assert csv['tipo'].iloc[-1] == 'Previsión'
        assert math.isclose(csv['consumo'].iloc[-1], individual['prediccion'])
    assert math.isclose(predecir_individual(historico, 'REP-0001')['prediccion'], 13/3)
    for funcion in (predecir_individual, obtener_historico):
        try:
            funcion(historico, 'NO-EXISTE')
        except ValueError:
            pass
        else:
            raise AssertionError('Código inexistente aceptado')
    print('80 repuestos: coincidencia exacta entre previsión global e individual.')
    print('36 meses observados por repuesto; previsión 2024-01.')
    print('Periodos 6, 12, 24 y completo; CSV de 37 filas: correctos.')
    print('Todas las comprobaciones de la vista individual superadas.')


if __name__ == '__main__':
    main()