from fastapi import APIRouter, HTTPException, Depends, Query
from typing import List, Optional
from datetime import datetime, timedelta
import pandas as pd
import numpy as np

from app.services.data_service import DataService
from app.core.database import get_db
from sqlalchemy.orm import Session

router = APIRouter()
data_service = DataService()

@router.get("/symbols")
async def get_supported_symbols():
    """Get list of supported trading symbols"""
    return {"symbols": data_service.supported_symbols}

@router.get("/{symbol}")
async def get_stock_data(
    symbol: str,
    period: str = Query("1mo", description="Data period: 1d, 5d, 1mo, 3mo, 6mo, 1y, 2y, 5y, 10y, ytd, max"),
    include_indicators: bool = Query(True, description="Include technical indicators")
):
    """Get stock data for a specific symbol"""
    try:
        # Fetch raw data
        df = await data_service.fetch_stock_data(symbol.upper(), period)
        
        if include_indicators:
            # Calculate technical indicators
            df = data_service.calculate_technical_indicators(df)
        
        # Convert to dict for JSON response
        data_dict = df.to_dict('records')
        
        # Convert datetime objects to strings and handle NaN values
        for record in data_dict:
            if 'Date' in record and pd.notna(record['Date']):
                record['Date'] = record['Date'].isoformat()
            
            # Ensure all numeric values are JSON serializable
            for key, value in record.items():
                if pd.isna(value) or value is None:
                    record[key] = None
                elif isinstance(value, (np.integer, np.floating)):
                    if np.isnan(value) or np.isinf(value):
                        record[key] = None
                    else:
                        record[key] = float(value)
        
        return {
            "symbol": symbol.upper(),
            "period": period,
            "data": data_dict,
            "count": len(data_dict)
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/{symbol}/summary")
async def get_stock_summary(symbol: str):
    """Get summary statistics for a symbol"""
    try:
        df = await data_service.fetch_stock_data(symbol.upper(), "1mo")
        df = data_service.calculate_technical_indicators(df)
        
        if df.empty:
            raise HTTPException(status_code=404, detail="No data found")
        
        # Calculate summary statistics
        latest = df.iloc[-1]
        first = df.iloc[0]
        
        # Handle NaN values safely
        def safe_round(value, decimals=2):
            if pd.isna(value) or value is None:
                return None
            return round(float(value), decimals)
        
        def safe_int(value):
            if pd.isna(value) or value is None:
                return 0
            return int(value)
        
        summary = {
            "symbol": symbol.upper(),
            "current_price": safe_round(latest['Close']),
            "open_price": safe_round(latest['Open']),
            "high_price": safe_round(latest['High']),
            "low_price": safe_round(latest['Low']),
            "volume": safe_int(latest['Volume']),
            "change": safe_round(latest['Close'] - first['Close']),
            "change_percent": safe_round(((latest['Close'] - first['Close']) / first['Close']) * 100) if first['Close'] != 0 else 0,
            "high_52w": safe_round(df['High'].max()),
            "low_52w": safe_round(df['Low'].min()),
            "avg_volume": safe_int(df['Volume'].mean()),
            "volatility": safe_round(df['Volatility'].iloc[-1], 4) if 'Volatility' in df.columns else None,
            "rsi": safe_round(latest['RSI']) if 'RSI' in df.columns else None,
            "trend_analysis": data_service.get_trend_analysis(df)
        }
        
        return summary
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/market/summary")
async def get_market_summary(symbols: Optional[str] = Query(None, description="Comma-separated list of symbols")):
    """Get market summary for multiple symbols"""
    try:
        if symbols:
            symbol_list = [s.strip().upper() for s in symbols.split(',')]
        else:
            symbol_list = data_service.supported_symbols[:10]  # Default to first 10 symbols
        
        summary = data_service.get_market_summary(symbol_list)
        return {"market_summary": summary}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/{symbol}/trend")
async def get_trend_analysis(symbol: str, period: str = "3mo"):
    """Get detailed trend analysis for a symbol"""
    try:
        df = await data_service.fetch_stock_data(symbol.upper(), period)
        df = data_service.calculate_technical_indicators(df)
        
        trend_analysis = data_service.get_trend_analysis(df)
        
        # Add additional trend metrics
        if len(df) >= 20:
            recent_20 = df.tail(20)
            trend_analysis.update({
                "price_momentum": round((recent_20['Close'].iloc[-1] - recent_20['Close'].iloc[0]) / recent_20['Close'].iloc[0] * 100, 2),
                "volume_trend": "Increasing" if recent_20['Volume'].iloc[-1] > recent_20['Volume'].mean() else "Decreasing",
                "volatility_trend": round(recent_20['Volatility'].mean(), 4) if 'Volatility' in recent_20.columns else None
            })
        
        return {
            "symbol": symbol.upper(),
            "period": period,
            "trend_analysis": trend_analysis
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))