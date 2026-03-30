import yfinance as yf
import pandas as pd
import os

def fetch_xauusd_data(period="3y", interval="1d"):
    """
    Extrae datos históricos del oro usando el ticker de Futuros de Oro (GC=F)
    como proxy directo y estable de XAU/USD.
    """
    ticker_symbol = "GC=F" # Ticker estable en Yahoo Finance para el Oro
    print(f"Extrayendo datos de Oro ({ticker_symbol}) | Periodo: {period} | Intervalo: {interval}...")
    
    gold = yf.Ticker(ticker_symbol)
    df = gold.history(period=period, interval=interval)
    
    # 1. Manejo de Errores: Verificar si el DataFrame está vacío
    if df.empty:
        print(f"Error: No se encontraron datos para el ticker {ticker_symbol}. La API podría estar fallando.")
        return None
    
    # 2. Limpieza estructural para Power BI
    df.reset_index(inplace=True)
    
    # Eliminar zonas horarias (timezone-naive) para evitar errores en Power BI / DAX
    if str(df['Date'].dtype) != 'datetime64[ns]':
         # Aseguramos la conversión correcta a datetime antes de quitar la zona horaria
         df['Date'] = pd.to_datetime(df['Date']).dt.tz_localize(None)
            
    # Seleccionar solo las columnas que nos interesan
    df = df[['Date', 'Open', 'High', 'Low', 'Close', 'Volume']]
    
    print(f"Extracción exitosa. {len(df)} registros obtenidos.")
    return df

if __name__ == "__main__":
    # 3. Manejo de Rutas Absolutas (Mejor práctica de Data Engineering)
    # Esto asegura que la carpeta 'data/raw' se cree en la raíz del proyecto, 
    # sin importar desde dónde ejecutes el script en la terminal.
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    raw_dir = os.path.join(base_dir, "data", "raw")
    os.makedirs(raw_dir, exist_ok=True)
    
    # Ejecutar la extracción
    df_oro = fetch_xauusd_data()
    
    # Guardar solo si se obtuvieron datos
    if df_oro is not None:
        output_path = os.path.join(raw_dir, "xauusd_historical.csv")
        df_oro.to_csv(output_path, index=False)
        print(f"Datos guardados exitosamente en: {output_path}")