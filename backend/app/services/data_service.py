import pandas as pd
import numpy as np
import yfinance as yf
from datetime import datetime, timedelta
from typing import List, Dict, Optional
import requests
import json

class DataService:
    def __init__(self):
        self.supported_symbols = [
            "AAPL", "GOOGL", "MSFT", "AMZN", "TSLA", "META", "NVDA", "NFLX",
            "BTC-USD", "ETH-USD", "ADA-USD", "DOT-USD", "LINK-USD"
        ]
    
    async def fetch_stock_data(self, symbol: str, period: str = "1mo") -> pd.DataFrame:
        """Fetch stock data from Yahoo Finance"""
        try:
            ticker = yf.Ticker(symbol)
            data = ticker.history(period=period)
            
            if data.empty:
                raise ValueError(f"No data found for symbol: {symbol}")
            
            # Reset index to make date a column
            data = data.reset_index()
            data['symbol'] = symbol
            
            return data
        except Exception as e:
            raise Exception(f"Error fetching data for {symbol}: {str(e)}")
    
    def calculate_technical_indicators(self, df: pd.DataFrame) -> pd.DataFrame:
        """Calculate technical indicators using pandas"""
        if df.empty:
            return df
        
        # Ensure we have the required columns
        required_cols = ['Close', 'High', 'Low', 'Volume']
        if not all(col in df.columns for col in required_cols):
            raise ValueError(f"Missing required columns. Expected: {required_cols}")
        
        # Calculate moving averages
        df['SMA_20'] = df['Close'].rolling(window=20).mean()
        df['SMA_50'] = df['Close'].rolling(window=50).mean()
        df['EMA_12'] = df['Close'].ewm(span=12).mean()
        df['EMA_26'] = df['Close'].ewm(span=26).mean()
        
        # Calculate RSI
        df['RSI'] = self._calculate_rsi(df['Close'])
        
        # Calculate MACD
        df['MACD'] = df['EMA_12'] - df['EMA_26']
        df['MACD_Signal'] = df['MACD'].ewm(span=9).mean()
        df['MACD_Histogram'] = df['MACD'] - df['MACD_Signal']
        
        # Calculate Bollinger Bands
        df['BB_Middle'] = df['Close'].rolling(window=20).mean()
        bb_std = df['Close'].rolling(window=20).std()
        df['BB_Upper'] = df['BB_Middle'] + (bb_std * 2)
        df['BB_Lower'] = df['BB_Middle'] - (bb_std * 2)
        
        # Calculate daily returns
        df['Daily_Return'] = df['Close'].pct_change()
        df['Cumulative_Return'] = (1 + df['Daily_Return']).cumprod() - 1
        
        # Calculate volatility
        df['Volatility'] = df['Daily_Return'].rolling(window=20).std() * np.sqrt(252)
        
        # Replace NaN values with None for JSON serialization
        df = df.replace({np.nan: None, np.inf: None, -np.inf: None})
        
        return df
    
    def _calculate_rsi(self, prices: pd.Series, window: int = 14) -> pd.Series:
        """Calculate Relative Strength Index"""
        delta = prices.diff()
        gain = (delta.where(delta > 0, 0)).rolling(window=window).mean()
        loss = (-delta.where(delta < 0, 0)).rolling(window=window).mean()
        rs = gain / loss
        rsi = 100 - (100 / (1 + rs))
        return rsi
    
    def get_market_summary(self, symbols: List[str]) -> Dict:
        """Get summary statistics for multiple symbols"""
        summary = {}
        
        for symbol in symbols:
            try:
                ticker = yf.Ticker(symbol)
                info = ticker.info
                hist = ticker.history(period="5d")
                
                if not hist.empty and len(hist) > 0:
                    current_price = hist['Close'].iloc[-1]
                    prev_price = hist['Close'].iloc[-2] if len(hist) > 1 else current_price
                    change = current_price - prev_price
                    change_percent = (change / prev_price) * 100 if prev_price != 0 else 0
                    
                    # Handle NaN values
                    current_price = float(current_price) if not pd.isna(current_price) else 0
                    change = float(change) if not pd.isna(change) else 0
                    change_percent = float(change_percent) if not pd.isna(change_percent) else 0
                    volume = int(hist['Volume'].iloc[-1]) if not pd.isna(hist['Volume'].iloc[-1]) else 0
                    
                    summary[symbol] = {
                        'current_price': round(current_price, 2),
                        'change': round(change, 2),
                        'change_percent': round(change_percent, 2),
                        'volume': volume,
                        'market_cap': info.get('marketCap', 'N/A'),
                        'pe_ratio': info.get('trailingPE', 'N/A'),
                        'name': info.get('longName', symbol)
                    }
                else:
                    summary[symbol] = {'error': 'No data available'}
            except Exception as e:
                summary[symbol] = {'error': str(e)}
        
        return summary
    
    def get_trend_analysis(self, df: pd.DataFrame) -> Dict:
        """Analyze trends in the data"""
        if df.empty:
            return {}
        
        latest_price = df['Close'].iloc[-1]
        sma_20 = df['SMA_20'].iloc[-1] if 'SMA_20' in df.columns else None
        sma_50 = df['SMA_50'].iloc[-1] if 'SMA_50' in df.columns else None
        
        # Determine trend
        trend = "Neutral"
        if sma_20 and sma_50:
            if latest_price > sma_20 > sma_50:
                trend = "Strong Uptrend"
            elif latest_price > sma_20:
                trend = "Uptrend"
            elif latest_price < sma_20 < sma_50:
                trend = "Strong Downtrend"
            elif latest_price < sma_20:
                trend = "Downtrend"
        
        # Calculate support and resistance levels
        recent_highs = df['High'].tail(20).max()
        recent_lows = df['Low'].tail(20).min()
        
        return {
            'trend': trend,
            'support_level': round(recent_lows, 2),
            'resistance_level': round(recent_highs, 2),
            'current_price': round(latest_price, 2),
            'sma_20': round(sma_20, 2) if sma_20 else None,
            'sma_50': round(sma_50, 2) if sma_50 else None
        }