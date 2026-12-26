'use client'

import { useState, useEffect } from 'react'
import { useQuery } from '@tanstack/react-query'
import { TrendingUp, TrendingDown, DollarSign, BarChart3, Download, RefreshCw } from 'lucide-react'
import { LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer, BarChart, Bar, PieChart, Pie, Cell } from 'recharts'
import { toast } from 'react-hot-toast'

import { api } from '@/lib/api'
import { SymbolSelector } from '@/components/SymbolSelector'
import { PeriodSelector } from '@/components/PeriodSelector'
import { LoadingSpinner } from '@/components/LoadingSpinner'
import { ErrorMessage } from '@/components/ErrorMessage'

interface StockData {
  Date: string
  Open: number
  High: number
  Low: number
  Close: number
  Volume: number
  SMA_20?: number
  SMA_50?: number
  RSI?: number
  MACD?: number
  Daily_Return?: number
}

interface SummaryData {
  current_price: number
  change: number
  change_percent: number
  volume: number
  market_cap: number
  pe_ratio: number
  name: string
}

const COLORS = ['#3b82f6', '#10b981', '#f59e0b', '#ef4444', '#8b5cf6', '#06b6d4']

export default function Dashboard() {
  const [selectedSymbol, setSelectedSymbol] = useState('AAPL')
  const [selectedPeriod, setSelectedPeriod] = useState('1mo')
  const [includeIndicators, setIncludeIndicators] = useState(true)

  // Fetch stock data
  const { data: stockData, isLoading: isLoadingData, error: dataError, refetch: refetchData } = useQuery({
    queryKey: ['stockData', selectedSymbol, selectedPeriod, includeIndicators],
    queryFn: () => api.getStockData(selectedSymbol, selectedPeriod, includeIndicators),
    enabled: !!selectedSymbol,
    refetchInterval: 30000, // Refetch every 30 seconds
  })

  // Fetch summary data
  const { data: summaryData, isLoading: isLoadingSummary } = useQuery({
    queryKey: ['summary', selectedSymbol],
    queryFn: () => api.getStockSummary(selectedSymbol),
    enabled: !!selectedSymbol,
  })

  // Fetch supported symbols
  const { data: symbolsData } = useQuery({
    queryKey: ['supportedSymbols'],
    queryFn: () => api.getSupportedSymbols(),
    refetchInterval: 60000, // Refetch every minute
  })

  const handleExportCSV = async () => {
    try {
      const response = await api.exportCSV(selectedSymbol, selectedPeriod, includeIndicators)
      const blob = new Blob([response], { type: 'text/csv' })
      const url = window.URL.createObjectURL(blob)
      const a = document.createElement('a')
      a.href = url
      a.download = `${selectedSymbol}_data_${selectedPeriod}.csv`
      document.body.appendChild(a)
      a.click()
      window.URL.revokeObjectURL(url)
      document.body.removeChild(a)
      toast.success('CSV exported successfully!')
    } catch (error) {
      toast.error('Failed to export CSV')
    }
  }

  const handleExportPDF = async () => {
    try {
      const response = await api.exportPDF(selectedSymbol, selectedPeriod, includeIndicators)
      const blob = new Blob([response], { type: 'application/pdf' })
      const url = window.URL.createObjectURL(blob)
      const a = document.createElement('a')
      a.href = url
      a.download = `${selectedSymbol}_report_${selectedPeriod}.pdf`
      document.body.appendChild(a)
      a.click()
      window.URL.revokeObjectURL(url)
      document.body.removeChild(a)
      toast.success('PDF exported successfully!')
    } catch (error) {
      toast.error('Failed to export PDF')
    }
  }

  if (dataError) {
    return <ErrorMessage message="Failed to load data. Please try again." />
  }

  return (
    <div className="min-h-screen bg-gray-50">
      {/* Header */}
      <header className="bg-white shadow-sm border-b border-gray-200">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex justify-between items-center h-16">
            <div className="flex items-center">
              <BarChart3 className="h-8 w-8 text-primary-600" />
              <h1 className="ml-2 text-2xl font-bold text-gray-900">Data Analytics Dashboard</h1>
            </div>
            <div className="flex items-center space-x-4">
              <button
                onClick={() => refetchData()}
                className="btn btn-secondary flex items-center space-x-2"
                disabled={isLoadingData}
              >
                <RefreshCw className={`h-4 w-4 ${isLoadingData ? 'animate-spin' : ''}`} />
                <span>Refresh</span>
              </button>
            </div>
          </div>
        </div>
      </header>

      <main className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        {/* Controls */}
        <div className="mb-8">
          <div className="card">
            <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
              <div>
                <label className="block text-sm font-medium text-gray-700 mb-2">Symbol</label>
                <SymbolSelector
                  value={selectedSymbol}
                  onChange={setSelectedSymbol}
                  symbols={symbolsData?.symbols || []}
                />
              </div>
              <div>
                <label className="block text-sm font-medium text-gray-700 mb-2">Period</label>
                <PeriodSelector
                  value={selectedPeriod}
                  onChange={setSelectedPeriod}
                />
              </div>
              <div className="flex items-end">
                <label className="flex items-center">
                  <input
                    type="checkbox"
                    checked={includeIndicators}
                    onChange={(e) => setIncludeIndicators(e.target.checked)}
                    className="rounded border-gray-300 text-primary-600 focus:ring-primary-500"
                  />
                  <span className="ml-2 text-sm text-gray-700">Include Technical Indicators</span>
                </label>
              </div>
            </div>
          </div>
        </div>

        {/* Summary Cards */}
        {summaryData && (
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6 mb-8">
            <div className="stat-card">
              <div className="flex items-center">
                <DollarSign className="h-8 w-8 text-primary-600" />
                <div className="ml-4">
                  <p className="text-sm font-medium text-gray-500">Current Price</p>
                  <p className="text-2xl font-bold text-gray-900">${summaryData.current_price}</p>
                </div>
              </div>
            </div>
            <div className="stat-card">
              <div className="flex items-center">
                {(summaryData.change ?? 0) >= 0 ? (
                  <TrendingUp className="h-8 w-8 text-success-600" />
                ) : (
                  <TrendingDown className="h-8 w-8 text-danger-600" />
                )}
                <div className="ml-4">
                  <p className="text-sm font-medium text-gray-500">Change</p>
                  <p className={`text-2xl font-bold ${(summaryData.change ?? 0) >= 0 ? 'text-success-600' : 'text-danger-600'}`}>
                    {(summaryData.change ?? 0) >= 0 ? '+' : ''}${summaryData.change ?? 0} ({summaryData.change_percent ?? 0}%)
                  </p>
                </div>
              </div>
            </div>
            <div className="stat-card">
              <div className="flex items-center">
                <BarChart3 className="h-8 w-8 text-primary-600" />
                <div className="ml-4">
                  <p className="text-sm font-medium text-gray-500">Volume</p>
                  <p className="text-2xl font-bold text-gray-900">{summaryData.volume.toLocaleString()}</p>
                </div>
              </div>
            </div>
            <div className="stat-card">
              <div className="flex items-center">
                <DollarSign className="h-8 w-8 text-primary-600" />
                <div className="ml-4">
                  <p className="text-sm font-medium text-gray-500">Market Cap</p>
                  <p className="text-2xl font-bold text-gray-900">
                    {summaryData.market_cap ? `$${(summaryData.market_cap / 1e9).toFixed(1)}B` : 'N/A'}
                  </p>
                </div>
              </div>
            </div>
          </div>
        )}

        {/* Charts */}
        {isLoadingData ? (
          <div className="flex justify-center items-center h-96">
            <LoadingSpinner />
          </div>
        ) : stockData?.data ? (
          <div className="space-y-8">
            {/* Price Chart */}
            <div className="chart-container">
              <div className="flex justify-between items-center mb-6">
                <h2 className="text-xl font-semibold text-gray-900">Price Chart</h2>
                <div className="flex space-x-2">
                  <button
                    onClick={handleExportCSV}
                    className="btn btn-secondary flex items-center space-x-2"
                  >
                    <Download className="h-4 w-4" />
                    <span>CSV</span>
                  </button>
                  <button
                    onClick={handleExportPDF}
                    className="btn btn-primary flex items-center space-x-2"
                  >
                    <Download className="h-4 w-4" />
                    <span>PDF</span>
                  </button>
                </div>
              </div>
              <div className="h-96">
                <ResponsiveContainer width="100%" height="100%">
                  <LineChart data={stockData.data}>
                    <CartesianGrid strokeDasharray="3 3" />
                    <XAxis 
                      dataKey="Date" 
                      tickFormatter={(value) => new Date(String(value)).toLocaleDateString()}
                    />
                    <YAxis />
                    <Tooltip 
                      labelFormatter={(value) => new Date(String(value)).toLocaleDateString()}
                      formatter={(value, name) => [`$${value}`, name]}
                    />
                    <Line 
                      type="monotone" 
                      dataKey="Close" 
                      stroke="#3b82f6" 
                      strokeWidth={2}
                      dot={false}
                    />
                    {includeIndicators && stockData.data[0]?.SMA_20 && (
                      <Line 
                        type="monotone" 
                        dataKey="SMA_20" 
                        stroke="#10b981" 
                        strokeWidth={1}
                        dot={false}
                      />
                    )}
                    {includeIndicators && stockData.data[0]?.SMA_50 && (
                      <Line 
                        type="monotone" 
                        dataKey="SMA_50" 
                        stroke="#f59e0b" 
                        strokeWidth={1}
                        dot={false}
                      />
                    )}
                  </LineChart>
                </ResponsiveContainer>
              </div>
            </div>

            {/* Volume Chart */}
            <div className="chart-container">
              <h2 className="text-xl font-semibold text-gray-900 mb-6">Volume</h2>
              <div className="h-64">
                <ResponsiveContainer width="100%" height="100%">
                  <BarChart data={stockData.data}>
                    <CartesianGrid strokeDasharray="3 3" />
                    <XAxis 
                      dataKey="Date" 
                      tickFormatter={(value) => new Date(String(value)).toLocaleDateString()}
                    />
                    <YAxis />
                    <Tooltip 
                      labelFormatter={(value) => new Date(String(value)).toLocaleDateString()}
                      formatter={(value) => [Number(value).toLocaleString(), 'Volume']}
                    />
                    <Bar dataKey="Volume" fill="#3b82f6" />
                  </BarChart>
                </ResponsiveContainer>
              </div>
            </div>

            {/* Technical Indicators */}
            {includeIndicators && stockData.data[0]?.RSI && (
              <div className="chart-container">
                <h2 className="text-xl font-semibold text-gray-900 mb-6">RSI (Relative Strength Index)</h2>
                <div className="h-64">
                  <ResponsiveContainer width="100%" height="100%">
                    <LineChart data={stockData.data}>
                      <CartesianGrid strokeDasharray="3 3" />
                      <XAxis 
                        dataKey="Date" 
                        tickFormatter={(value) => new Date(String(value)).toLocaleDateString()}
                      />
                      <YAxis domain={[0, 100]} />
                      <Tooltip 
                        labelFormatter={(value) => new Date(String(value)).toLocaleDateString()}
                        formatter={(value) => [typeof value === 'number' ? value.toFixed(2) : value, 'RSI']}
                      />
                      <Line 
                        type="monotone" 
                        dataKey="RSI" 
                        stroke="#8b5cf6" 
                        strokeWidth={2}
                        dot={false}
                      />
                      <Line 
                        type="monotone" 
                        dataKey="70" 
                        stroke="#ef4444" 
                        strokeWidth={1}
                        strokeDasharray="5 5"
                        dot={false}
                      />
                      <Line 
                        type="monotone" 
                        dataKey="30" 
                        stroke="#10b981" 
                        strokeWidth={1}
                        strokeDasharray="5 5"
                        dot={false}
                      />
                    </LineChart>
                  </ResponsiveContainer>
                </div>
              </div>
            )}
          </div>
        ) : (
          <div className="text-center py-12">
            <p className="text-gray-500">No data available. Please select a symbol and period.</p>
          </div>
        )}
      </main>
    </div>
  )
}
