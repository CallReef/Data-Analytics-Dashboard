import axios from 'axios'

const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000'

const client = axios.create({
  baseURL: `${API_BASE_URL}/api`,
  timeout: 30000,
})

export interface StockRecord {
  Date: string
  Open: number | null
  High: number | null
  Low: number | null
  Close: number | null
  Volume: number | null
  RSI?: number | null
  MACD?: number | null
  SMA_20?: number | null
  SMA_50?: number | null
  Bollinger_Upper?: number | null
  Bollinger_Lower?: number | null
}

export interface StockDataResponse {
  symbol: string
  period: string
  data: StockRecord[]
  count: number
}

export interface StockSummary {
  symbol: string
  current_price: number | null
  open_price: number | null
  high_price: number | null
  low_price: number | null
  volume: number
  change: number | null
  change_percent: number | null
  high_52w: number | null
  low_52w: number | null
  avg_volume: number
  volatility: number | null
  rsi: number | null
  market_cap?: number | null
  trend_analysis?: Record<string, unknown>
}

export const api = {
  async getStockData(
    symbol: string,
    period: string,
    includeIndicators: boolean
  ): Promise<StockDataResponse> {
    const { data } = await client.get<StockDataResponse>(`/data/${symbol}`, {
      params: { period, include_indicators: includeIndicators },
    })
    return data
  },

  async getStockSummary(symbol: string): Promise<StockSummary> {
    const { data } = await client.get<StockSummary>(`/data/${symbol}/summary`)
    return data
  },

  async getSupportedSymbols(): Promise<{ symbols: string[] }> {
    const { data } = await client.get<{ symbols: string[] }>('/data/symbols')
    return data
  },

  async exportCSV(
    symbol: string,
    period: string,
    includeIndicators: boolean
  ): Promise<Blob> {
    const { data } = await client.get(`/export/csv/${symbol}`, {
      params: { period, include_indicators: includeIndicators },
      responseType: 'blob',
    })
    return data
  },

  async exportPDF(
    symbol: string,
    period: string,
    includeIndicators: boolean
  ): Promise<Blob> {
    const { data } = await client.get(`/export/pdf/${symbol}`, {
      params: { period, include_indicators: includeIndicators },
      responseType: 'blob',
    })
    return data
  },
}

export default api
