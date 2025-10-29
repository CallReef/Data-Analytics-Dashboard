import { AlertCircle } from 'lucide-react'

interface ErrorMessageProps {
  message: string
  onRetry?: () => void
}

export function ErrorMessage({ message, onRetry }: ErrorMessageProps) {
  return (
    <div className="min-h-screen bg-gray-50 flex items-center justify-center">
      <div className="max-w-md w-full bg-white shadow-lg rounded-lg p-6">
        <div className="flex items-center">
          <AlertCircle className="h-8 w-8 text-red-500" />
          <div className="ml-3">
            <h3 className="text-lg font-medium text-gray-900">Error</h3>
            <p className="text-sm text-gray-500 mt-1">{message}</p>
          </div>
        </div>
        {onRetry && (
          <div className="mt-6">
            <button
              onClick={onRetry}
              className="btn btn-primary w-full"
            >
              Try Again
            </button>
          </div>
        )}
      </div>
    </div>
  )
}