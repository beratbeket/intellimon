import pandas as pd
from sklearn.linear_model import LinearRegression
import numpy as np

def metrik_tahmin_et(cpu_listesi,ram_listesi):
    if len(cpu_listesi) < 10: return "Yetersiz veri, veri bekleniyor...","",0
    X = pd.DataFrame(range(len(cpu_listesi)))
    model = LinearRegression().fit(X, cpu_listesi)
    
    X_predict = pd.DataFrame([[len(cpu_listesi) + 10]])
    tahmin = model.predict(X_predict)[0]
    tahmin = max(0,min(100,tahmin))

    # if len(cpu_listesi) < 10: return "Yetersiz veri, veri bekleniyor..."
    # X1 = pd.DataFrame(range(len(cpu_listesi)))                              ''' ram basamak olarak yükseldiği için lineer regresyon eğimi uçuruyomuş'''
    # model = LinearRegression().fit(X1, ram_listesi)
    
    # tahmin = model.predict([[len(ram_listesi) + 10]])[0]
    # tahmin = max(0,min(100,tahmin))
    
    
    egim = model.coef_[0]
    if egim > 0:
        ok = "📈"
    elif egim < 0: 
        ok = "📉"
    else:
        ok = "---"
    
    return f"{tahmin:.2f}", ok, egim
