import json
from pathlib import Path

import joblib
import pandas as pd
import pytest
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

ROOT = Path(__file__).resolve().parent
RESULTADOS = ROOT / 'resultados_v2'
CLASES = ['Alto', 'Medio', 'Bajo']


@pytest.fixture(scope='module')
def datos():
    return pd.read_csv(ROOT / 'datos' / 'datos_regulatorios.csv')


@pytest.fixture(scope='module')
def predicciones():
    return pd.read_csv(RESULTADOS / 'predicciones_prueba_v2.csv')


@pytest.fixture(scope='module')
def metricas():
    return json.loads((RESULTADOS / 'metricas_v2.json').read_text(encoding='utf-8'))


@pytest.fixture(scope='module')
def modelo():
    return joblib.load(RESULTADOS / 'modelo_regulatorio_v2.pkl')


def test_integridad_datos(datos):
    assert {'descripcion', 'complejidad', 'particion'} <= set(datos.columns)
    assert len(datos) == 60
    assert not datos[['descripcion', 'complejidad', 'particion']].isna().any().any()
    assert datos.descripcion.str.strip().ne('').all()


def test_equilibrio_categorias(datos):
    assert datos.complejidad.value_counts().to_dict() == dict.fromkeys(CLASES, 20)


def test_descripciones_sin_duplicados(datos):
    normalizadas = datos.descripcion.str.casefold().str.split().str.join(' ')
    assert normalizadas.is_unique


def test_particiones(datos):
    assert datos.particion.value_counts().to_dict() == {'entrenamiento': 48, 'prueba': 12}
    for nombre, cantidad in [('entrenamiento', 16), ('prueba', 4)]:
        assert datos.loc[datos.particion == nombre, 'complejidad'].value_counts().to_dict() == dict.fromkeys(CLASES, cantidad)


def test_correspondencia_prueba(datos, predicciones):
    assert {'descripcion', 'esperado', 'obtenido'} <= set(predicciones.columns)
    assert len(predicciones) == 12
    assert not predicciones.isna().any().any()
    assert predicciones.descripcion.is_unique
    referencia = datos.loc[datos.particion == 'prueba'].set_index('descripcion').complejidad.to_dict()
    assert predicciones.set_index('descripcion').esperado.to_dict() == referencia


def test_modelo_real(modelo, predicciones):
    assert set(modelo.classes_) == set(CLASES)
    resultado = modelo.predict(predicciones.descripcion)
    assert len(resultado) == 12
    assert set(resultado) <= set(CLASES)
    assert list(resultado) == predicciones.obtenido.tolist()


def test_exactitud(predicciones, metricas):
    assert metricas['n_entrenamiento'] == 48
    assert metricas['n_prueba'] == 12
    assert accuracy_score(predicciones.esperado, predicciones.obtenido) == pytest.approx(metricas['accuracy'])


def test_f1_por_clase(predicciones, metricas):
    reporte = classification_report(predicciones.esperado, predicciones.obtenido, labels=CLASES, output_dict=True, zero_division=0)
    for clase in CLASES + ['macro avg']:
        for indicador in ['precision', 'recall', 'f1-score', 'support']:
            assert reporte[clase][indicador] == pytest.approx(metricas['reporte_clasificacion'][clase][indicador])


def test_matriz_confusion(predicciones, metricas):
    assert metricas['clases'] == CLASES
    matriz = confusion_matrix(predicciones.esperado, predicciones.obtenido, labels=CLASES)
    assert matriz.tolist() == metricas['matriz_confusion']
