'use client'

import { useState } from 'react'
import SearchBar from '@/components/SearchBar'
import ProductGrid from '@/components/ProductGrid'
import { Product } from '@/types/product'

export default function Home() {
  const [products, setProducts] = useState<Product[]>([])
  const [loading, setLoading] = useState(false)
  const [query, setQuery] = useState('')
  const [error, setError] = useState('')

  const handleSearch = async (searchQuery: string) => {
    if (!searchQuery.trim()) return

    setLoading(true)
    setError('')
    setQuery(searchQuery)

    try {
      const response = await fetch(`http://localhost:8000/search/${encodeURIComponent(searchQuery)}`)
      
      if (!response.ok) {
        throw new Error('Failed to fetch products')
      }

      const data = await response.json()
      setProducts(data.products || [])
    } catch (err) {
      setError('Failed to load products. Make sure the backend is running on port 8000.')
      console.error('Error:', err)
      setProducts([])
    } finally {
      setLoading(false)
    }
  }

  return (
    <main className="min-h-screen bg-gradient-to-br from-purple-50 via-white to-orange-50">
      {/* Header */}
      <div className="bg-white shadow-sm border-b">
        <div className="max-w-7xl mx-auto px-4 py-6 sm:px-6 lg:px-8">
          <div className="flex items-center justify-between">
            <div>
              <h1 className="text-3xl font-bold text-gray-900">
                <span className="bg-gradient-to-r from-purple-600 to-orange-500 bg-clip-text text-transparent">
                  PriceCompare
                </span>
              </h1>
              <p className="text-gray-600 mt-1">Compare prices across Zepto, Swiggy Instamart & more</p>
            </div>
            <div className="flex gap-2">
              <span className="px-3 py-1 bg-purple-100 text-purple-700 rounded-full text-sm font-medium">
                Zepto
              </span>
              <span className="px-3 py-1 bg-orange-100 text-orange-700 rounded-full text-sm font-medium">
                Swiggy
              </span>
            </div>
          </div>
        </div>
      </div>

      {/* Search Section */}
      <div className="max-w-7xl mx-auto px-4 py-8 sm:px-6 lg:px-8">
        <SearchBar onSearch={handleSearch} loading={loading} />

        {/* Error Message */}
        {error && (
          <div className="mt-6 bg-red-50 border border-red-200 text-red-700 px-4 py-3 rounded-lg">
            <p className="font-medium">⚠️ Error</p>
            <p className="text-sm mt-1">{error}</p>
          </div>
        )}

        {/* Loading State */}
        {loading && (
          <div className="mt-8 text-center">
            <div className="inline-block animate-spin rounded-full h-12 w-12 border-b-2 border-purple-600"></div>
            <p className="mt-4 text-gray-600">Searching across platforms...</p>
          </div>
        )}

        {/* Results */}
        {!loading && products.length > 0 && (
          <div className="mt-8">
            <div className="flex items-center justify-between mb-6">
              <h2 className="text-2xl font-bold text-gray-900">
                Results for "{query}"
                <span className="ml-3 text-sm font-normal text-gray-500">
                  ({products.length} products found)
                </span>
              </h2>
            </div>
            <ProductGrid products={products} />
          </div>
        )}

        {/* Empty State */}
        {!loading && !error && products.length === 0 && query === '' && (
          <div className="mt-16 text-center">
            <div className="text-6xl mb-4">🛒</div>
            <h2 className="text-2xl font-bold text-gray-900 mb-2">
              Find the Best Prices
            </h2>
            <p className="text-gray-600 max-w-md mx-auto">
              Search for any product and compare prices across multiple quick commerce platforms instantly
            </p>
          </div>
        )}

        {/* No Results */}
        {!loading && products.length === 0 && query !== '' && !error && (
          <div className="mt-16 text-center">
            <div className="text-6xl mb-4">⚠️</div>
            <h2 className="text-2xl font-bold text-gray-900 mb-2">
              No products found
            </h2>
            <p className="text-gray-600 max-w-xl mx-auto mb-4">
              Web scraping couldn't retrieve products from the platforms. This could be due to:
            </p>
            <div className="max-w-md mx-auto text-left bg-yellow-50 border border-yellow-200 rounded-lg p-4">
              <ul className="text-sm text-gray-700 space-y-2">
                <li>• <strong>Anti-bot protection</strong> - Platforms block automated requests</li>
                <li>• <strong>Location required</strong> - Need to select delivery location</li>
                <li>• <strong>Login required</strong> - Some content needs authentication</li>
                <li>• <strong>Dynamic content</strong> - JavaScript rendering issues</li>
              </ul>
            </div>
            <div className="mt-6">
              <p className="text-sm text-gray-500">
                Tip: Check backend logs at <code className="bg-gray-100 px-2 py-1 rounded">/tmp/server.log</code>
              </p>
            </div>
          </div>
        )}
      </div>

      {/* Footer */}
      <footer className="mt-16 bg-white border-t">
        <div className="max-w-7xl mx-auto px-4 py-6 sm:px-6 lg:px-8">
          <p className="text-center text-gray-500 text-sm">
            Compare prices across Zepto, Swiggy Instamart & more • Built with Next.js & FastAPI
          </p>
        </div>
      </footer>
    </main>
  )
}

