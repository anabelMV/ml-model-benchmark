# config.py - Configuración centralizada
DATASETS = {
    'california_housing': {
        'name': 'California Housing',
        'target': 'MedHouseVal'
    },
    'diabetes': {
        'name': 'Diabetes', 
        'target': 'target'
    }
}

MODELS = {
    'LinearRegression': {},
    'RandomForest': {'n_estimators': 100, 'random_state': 42},
    'GradientBoosting': {'n_estimators': 100, 'random_state': 42},
    'SVR': {'kernel': 'rbf'},
    'KNN': {'n_neighbors': 5}
}

METRICS = ['MAE', 'RMSE', 'R2', 'Training_Time']