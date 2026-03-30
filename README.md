# 📈 XAUUSD Risk-Reward Algorithmic Analyzer

![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)
![Pandas](https://img.shields.io/badge/Pandas-Data_Manipulation-150458.svg)
![Power BI](https://img.shields.io/badge/Power_BI-DAX_&_BI-F2C811.svg)
![Finance](https://img.shields.io/badge/Domain-Algorithmic_Trading-success.svg)

## 📌 Visión General
Este proyecto es una arquitectura de datos end-to-end diseñada para evaluar la viabilidad matemática de estrategias de trading algorítmico en el par **XAUUSD (Oro)**. 

A diferencia de los dashboards descriptivos tradicionales, esta herramienta integra un motor de extracción en **Python**, una simulación predictiva de gestión de riesgo (Stop Loss dinámico basado en volatilidad ATR) y una capa analítica en **Power BI** para evaluar el desempeño financiero.

![Dashboard Preview](./assets/dashboard_preview.png)

## 🧠 Lógica de Negocio y Gestión de Riesgo
El núcleo del simulador no busca predecir el futuro con 100% de precisión, sino aplicar una **Esperanza Matemática Positiva** mediante un estricto control de riesgo:
* **Entradas:** Cruce de Medias Móviles (SMA 10 > SMA 50) para detectar tendencias.
* **Riesgo Dinámico (Stop Loss):** Calculado usando el *Average True Range (ATR)* de 14 días (1.5x ATR).
* **Ratio Riesgo/Beneficio (Take Profit):** Fijado matemáticamente en **3:1**. Se asume una ganancia triple por cada unidad de riesgo.

## 📊 Hallazgos Clave (Business Insights)
A través del backtesting de los últimos 3 años (750+ días hábiles), la estrategia demostró:
- **Win Rate (50.00%):** A pesar de ganar solo la mitad de las operaciones, la gestión de riesgo sostiene el modelo.
- **Profit Factor (3.05):** El sistema genera más de 3 dólares de ganancia bruta por cada dólar de pérdida.
- **Equity Curve Resiliente:** El modelo absorbe el *drawdown* de las operaciones perdedoras gracias a la asimetría del ratio 3:1.

## 🏗️ Arquitectura Técnica
1. **Data Engineering (`data_fetcher.py`):** Extracción automatizada de datos históricos mediante la API de `yfinance`, con limpieza de zonas horarias para compatibilidad BI.
2. **Data Science (`strategy_simulator.py`):** Feature engineering de indicadores financieros (SMA, ATR) y simulación lógica iterativa de operaciones (Backtesting).
3. **Business Intelligence (`Power BI`):** Modelado de datos e implementación de medidas **DAX** complejas (Profit Factor, Equity Curve acumulada) en un entorno de alto contraste visual.

## 🚀 Cómo reproducir este entorno
```bash
# 1. Clonar el repositorio
git clone [https://github.com/BGIA1/XAUUSD-Risk-Reward-Analyzer.git](https://github.com/BGIA1/XAUUSD-Risk-Reward-Analyzer.git)

# 2. Crear y activar entorno virtual
python -m venv venv
source venv/bin/activate  # En Windows: .\venv\Scripts\activate

# 3. Instalar dependencias
pip install -r requirements.txt

# 4. Ejecutar la tubería de datos
python src/data_fetcher.py
python src/strategy_simulator.py