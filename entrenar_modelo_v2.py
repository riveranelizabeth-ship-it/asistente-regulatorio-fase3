"""Entrenamiento y evaluación reproducible del clasificador de complejidad jurídico-regulatoria."""
from pathlib import Path
import json
import joblib
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, confusion_matrix, accuracy_score
from sklearn.pipeline import Pipeline

ROOT = Path(__file__).resolve().parent
DATA = ROOT / 'datos' / 'datos_regulatorios.csv'
OUT = ROOT / 'resultados_v2'
CLASES = ['Alto', 'Medio', 'Bajo']


def main():
    if not DATA.is_file():
        raise FileNotFoundError(f'Archivo de datos requerido no encontrado: {DATA}')
    df = pd.read_csv(DATA, encoding='utf-8-sig')
    required = {'descripcion', 'complejidad', 'particion'}
    if not required.issubset(df.columns):
        raise ValueError(f'Faltan columnas: {sorted(required - set(df.columns))}')
    if df[list(required)].isna().any().any():
        raise ValueError('Hay valores vacíos en los datos.')
    if not df['complejidad'].isin(CLASES).all():
        raise ValueError('Hay categorías desconocidas.')
    if not df['particion'].isin(['entrenamiento', 'prueba']).all():
        raise ValueError('La partición debe ser entrenamiento o prueba.')
    if df['descripcion'].astype(str).str.strip().eq('').any():
        raise ValueError('Hay descripciones vacías.')
    if df['descripcion'].duplicated().any():
        raise ValueError('Hay descripciones duplicadas: revisar posible fuga de datos.')

    train = df[df['particion'] == 'entrenamiento']
    test = df[df['particion'] == 'prueba']
    if set(train['complejidad']) != set(CLASES) or set(test['complejidad']) != set(CLASES):
        raise ValueError('Ambas particiones deben contener las tres clases.')

    model = Pipeline([
        ('vectorizador', TfidfVectorizer(ngram_range=(1, 2), lowercase=True)),
        ('clasificador', LogisticRegression(max_iter=2000, class_weight='balanced', random_state=42)),
    ])
    model.fit(train['descripcion'], train['complejidad'])
    pred = model.predict(test['descripcion'])
    report = classification_report(test['complejidad'], pred, labels=CLASES,
                                   output_dict=True, zero_division=0)
    matrix = confusion_matrix(test['complejidad'], pred, labels=CLASES)
    OUT.mkdir(exist_ok=True)
    joblib.dump(model, OUT / 'modelo_regulatorio_v2.pkl')
    (OUT / 'metricas_v2.json').write_text(json.dumps({
        'n_entrenamiento': len(train), 'n_prueba': len(test),
        'clases': CLASES, 'accuracy': accuracy_score(test['complejidad'], pred),
        'reporte_clasificacion': report, 'matriz_confusion': matrix.tolist(),
        'nota': 'Evaluación exploratoria con ejemplos sintéticos; no equivale a validación de producción.'
    }, ensure_ascii=False, indent=2), encoding='utf-8')
    pd.DataFrame({'descripcion': test['descripcion'], 'esperado': test['complejidad'],
                  'obtenido': pred}).to_csv(OUT / 'predicciones_prueba_v2.csv', index=False)
    print(f'Entrenamiento: {len(train)} ejemplos | Prueba: {len(test)} ejemplos')
    print(classification_report(test['complejidad'], pred, labels=CLASES, zero_division=0))
    print('Matriz de confusión (filas=reales, columnas=predichas):')
    print('Orden de clases:', ', '.join(CLASES))
    print(matrix)
    print(f'Archivos guardados en: {OUT}')


if __name__ == '__main__':
    main()
