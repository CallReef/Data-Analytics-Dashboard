'use client'

import { useState, useEffect } from 'react'
import { useQuery } from '@tanstack/react-query'
import { api } from '@/lib/api'

interface SymbolSelectorProps {
  value: string
  onChange: (value: string) => void
  symbols?: string[]
}

export function SymbolSelector({ value, onChange, symbols: propSymbols }: SymbolSelectorProps) {
  const [searchTerm, setSearchTerm] = useState('')
  const [isOpen, setIsOpen] = useState(false)

  const { data: symbolsData } = useQuery({
    queryKey: ['supportedSymbols'],
    queryFn: () => api.getSupportedSymbols(),
    enabled: !propSymbols,
  })

  const symbols = propSymbols || symbolsData?.symbols || []
  const filteredSymbols = symbols.filter((symbol: string) =>
    symbol.toLowerCase().includes(searchTerm.toLowerCase())
  )

  const handleSelect = (symbol: string) => {
    onChange(symbol)
    setIsOpen(false)
    setSearchTerm('')
  }

  return (
    <div className="relative">
      <div className="relative">
        <input
          type="text"
          value={isOpen ? searchTerm : value}
          onChange={(e) => {
            setSearchTerm(e.target.value)
            if (!isOpen) setIsOpen(true)
          }}
          onFocus={() => setIsOpen(true)}
          className="input pr-10"
          placeholder="Select or search symbol..."
        />
        <div className="absolute inset-y-0 right-0 flex items-center pr-3">
          <svg
            className="h-5 w-5 text-gray-400"
            fill="none"
            stroke="currentColor"
            viewBox="0 0 24 24"
          >
            <path
              strokeLinecap="round"
              strokeLinejoin="round"
              strokeWidth={2}
              d="M19 9l-7 7-7-7"
            />
          </svg>
        </div>
      </div>

      {isOpen && (
        <div className="absolute z-10 mt-1 w-full bg-white shadow-lg max-h-60 rounded-md py-1 text-base ring-1 ring-black ring-opacity-5 overflow-auto focus:outline-none sm:text-sm">
          {filteredSymbols.length > 0 ? (
            filteredSymbols.map((symbol: string) => (
              <div
                key={symbol}
                className="cursor-pointer select-none relative py-2 pl-3 pr-9 hover:bg-primary-50 hover:text-primary-900"
                onClick={() => handleSelect(symbol)}
              >
                <span className="font-normal block truncate">{symbol}</span>
              </div>
            ))
          ) : (
            <div className="cursor-pointer select-none relative py-2 pl-3 pr-9 text-gray-500">
              No symbols found
            </div>
          )}
        </div>
      )}

      {/* Overlay to close dropdown */}
      {isOpen && (
        <div
          className="fixed inset-0 z-0"
          onClick={() => setIsOpen(false)}
        />
      )}
    </div>
  )
}
