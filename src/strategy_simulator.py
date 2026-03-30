import pandas as pd
import numpy as np
import os

def calculate_indicators(df):
    """Calcula Medias Móviles y el ATR (Average True Range) para la volatilidad."""
    # Medias móviles para detectar tendencias (Rápida de 10 días, Lenta de 50 días)
    df['SMA_10'] = df['Close'].rolling(window=10).mean()
    df['SMA_50'] = df['Close'].rolling(window=50).mean()
    
    # Cálculo del ATR (Volatilidad de los últimos 14 días)
    df['H-L'] = df['High'] - df['Low']
    df['H-PC'] = abs(df['High'] - df['Close'].shift(1))
    df['L-PC'] = abs(df['Low'] - df['Close'].shift(1))
    df['TR'] = df[['H-L', 'H-PC', 'L-PC']].max(axis=1)
    df['ATR_14'] = df['TR'].rolling(window=14).mean()
    
    # Limpiar columnas temporales
    df.drop(['H-L', 'H-PC', 'L-PC', 'TR'], axis=1, inplace=True)
    return df.dropna().reset_index(drop=True)

def simulate_3to1_strategy(df):
    """
    Simula entradas de compra basadas en cruce de medias.
    Aplica el ratio Riesgo:Beneficio de 1:3 usando el ATR.
    """
    trades = []
    
    for i in range(1, len(df)):
        # Condición de Entrada: SMA_10 cruza hacia arriba la SMA_50
        if df.loc[i-1, 'SMA_10'] <= df.loc[i-1, 'SMA_50'] and df.loc[i, 'SMA_10'] > df.loc[i, 'SMA_50']:
            
            entry_date = df.loc[i, 'Date']
            entry_price = df.loc[i, 'Close']
            
            # Gestión de Riesgo Dinámica (Basada en la volatilidad del oro)
            risk_per_trade = df.loc[i, 'ATR_14'] * 1.5 # Riesgo = 1.5 veces el movimiento diario promedio
            stop_loss = entry_price - risk_per_trade
            take_profit = entry_price + (risk_per_trade * 3) # EL ATÁJO LÓGICO: Ratio 3 a 1
            
            # Buscar el resultado en los días futuros
            outcome = "Open"
            exit_date = None
            pnl = 0 # Profit and Loss
            
            for j in range(i+1, len(df)):
                # Si el precio cae y toca el Stop Loss
                if df.loc[j, 'Low'] <= stop_loss:
                    outcome = "Loss"
                    exit_date = df.loc[j, 'Date']
                    pnl = -risk_per_trade
                    break
                # Si el precio sube y toca el Take Profit (3x)
                elif df.loc[j, 'High'] >= take_profit:
                    outcome = "Win"
                    exit_date = df.loc[j, 'Date']
                    pnl = risk_per_trade * 3
                    break
            
            # Registrar la operación
            trades.append({
                'Entry_Date': entry_date,
                'Exit_Date': exit_date,
                'Type': 'Buy',
                'Entry_Price': round(entry_price, 2),
                'Stop_Loss': round(stop_loss, 2),
                'Take_Profit': round(take_profit, 2),
                'Outcome': outcome,
                'PnL': round(pnl, 2)
            })
            
    return pd.DataFrame(trades)

if __name__ == "__main__":
    # Rutas absolutas
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    raw_path = os.path.join(base_dir, "data", "raw", "xauusd_historical.csv")
    processed_dir = os.path.join(base_dir, "data", "processed")
    os.makedirs(processed_dir, exist_ok=True)
    
    # 1. Cargar datos raw
    print("Cargando datos históricos...")
    df_raw = pd.read_csv(raw_path)
    
    # 2. Calcular indicadores
    print("Calculando volatilidad (ATR) y tendencias (SMA)...")
    df_indicators = calculate_indicators(df_raw)
    
    # 3. Simular la estrategia
    print("Simulando backtesting con ratio 3:1...")
    df_trades = simulate_3to1_strategy(df_indicators)
    
    # 4. Guardar resultados
    if not df_trades.empty:
        output_path = os.path.join(processed_dir, "strategy_results.csv")
        df_trades.to_csv(output_path, index=False)
        
        # Resumen rápido en consola para que veas el poder de lo que acabas de hacer
        wins = len(df_trades[df_trades['Outcome'] == 'Win'])
        losses = len(df_trades[df_trades['Outcome'] == 'Loss'])
        total_pnl = df_trades['PnL'].sum()
        
        print("\n--- RESUMEN DE LA ESTRATEGIA ---")
        print(f"Total de operaciones: {len(df_trades)}")
        print(f"Ganadoras: {wins}")
        print(f"Perdedoras: {losses}")
        print(f"Win Rate: {round((wins/(wins+losses))*100, 2)}%" if (wins+losses)>0 else "N/A")
        print(f"Ganancia/Pérdida Neta Acumulada: ${round(total_pnl, 2)}")
        print(f"Resultados guardados en: {output_path}")
    else:
        print("No se generaron operaciones con esta configuración.")