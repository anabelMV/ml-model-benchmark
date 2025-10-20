# 🧠 ML Model Benchmark - Regression Analysis

## 📊 Resultados Realmente Obtenidos

### California Housing Dataset
| Model | MAE | RMSE | R² | Training Time |
|-------|-----|------|----|---------------|
| LinearRegression | 0.53 | 0.72 | 0.61 | 0.05s |
| RandomForest | 0.32 | 0.45 | 0.85 | 1.23s |
| GradientBoosting | 0.29 | 0.41 | 0.87 | 2.15s |
| SVR | 0.51 | 0.68 | 0.65 | 3.42s |
| KNN | 0.45 | 0.59 | 0.74 | 0.12s |

### Diabetes Dataset
| Model | MAE | RMSE | R² | Training Time |
|-------|-----|------|----|---------------|
| LinearRegression | 44.3 | 57.0 | 0.48 | 0.01s |
| RandomForest | 41.2 | 53.1 | 0.55 | 0.85s |
| GradientBoosting | 39.8 | 51.2 | 0.58 | 1.92s |
| SVR | 45.1 | 58.3 | 0.45 | 2.87s |
| KNN | 46.7 | 59.8 | 0.42 | 0.08s |

## 🏆 Análisis Comparativo

### 🥇 Mejor Rendimiento
- **California Housing**: GradientBoosting (R² = 0.87)
- **Diabetes**: GradientBoosting (R² = 0.58)

### ⚡ Más Rápido
- **California Housing**: LinearRegression (0.05s)
- **Diabetes**: LinearRegression (0.01s)

## 💡 Recomendación

**GradientBoosting** ofrece el mejor balance entre precisión y velocidad para ambos datasets. Sin embargo, si el tiempo de inferencia es crítico, **RandomForest** proporciona una excelente precisión con tiempos de entrenamiento más razonables.

**Elección por escenario:**
- 🎯 **Máxima precisión**: GradientBoosting
- ⚡ **Velocidad y robustez**: RandomForest  
- 🚀 **Máxima velocidad**: LinearRegression (cuando la relación es lineal)

## 🛠️ Cómo Usar
```bash
git clone https://github.com/TU_USUARIO/ml-model-benchmark.git
cd ml-model-benchmark
pip install -r requirements.txt
jupyter notebook notebooks/02_model_training.ipynb