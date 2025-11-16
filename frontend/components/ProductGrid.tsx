'use client'

import { Product } from '@/types/product'
import ProductCard from './ProductCard'

interface ProductGridProps {
  products: Product[]
}

export default function ProductGrid({ products }: ProductGridProps) {
  // Group products by platform
  const groupedByPlatform = products.reduce((acc, product) => {
    if (!acc[product.platform]) {
      acc[product.platform] = []
    }
    acc[product.platform].push(product)
    return acc
  }, {} as Record<string, Product[]>)

  // Find cheapest product overall
  const cheapestProduct = products.reduce((min, product) => 
    product.price < min.price ? product : min
  , products[0])

  return (
    <div className="space-y-8">
      {/* Price Overview */}
      <div className="bg-gradient-to-r from-purple-50 to-orange-50 rounded-2xl p-6 border border-purple-100">
        <div className="flex items-center justify-between flex-wrap gap-4">
          <div>
            <h3 className="text-lg font-semibold text-gray-900">Best Price Found</h3>
            <p className="text-3xl font-bold text-purple-600 mt-1">₹{cheapestProduct.price}</p>
            {cheapestProduct.original_price && (
              <p className="text-sm text-gray-500 line-through mt-1">
                ₹{cheapestProduct.original_price}
              </p>
            )}
          </div>
          <div className="text-right">
            <p className="text-sm text-gray-600">Available on</p>
            <p className="text-xl font-semibold text-gray-900">{cheapestProduct.platform}</p>
            {cheapestProduct.discount && (
              <span className="inline-block mt-2 px-3 py-1 bg-green-100 text-green-700 rounded-full text-sm font-medium">
                {cheapestProduct.discount}
              </span>
            )}
          </div>
        </div>
      </div>

      {/* Products by Platform */}
      {Object.entries(groupedByPlatform).map(([platform, platformProducts]) => (
        <div key={platform} className="space-y-4">
          <div className="flex items-center gap-3">
            <h3 className="text-xl font-bold text-gray-900">{platform}</h3>
            <span className="px-3 py-1 bg-gray-100 text-gray-600 rounded-full text-sm">
              {platformProducts.length} products
            </span>
          </div>
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4 gap-4">
            {platformProducts.map((product, index) => (
              <ProductCard 
                key={`${platform}-${index}`} 
                product={product}
                isCheapest={product.price === cheapestProduct.price}
              />
            ))}
          </div>
        </div>
      ))}

      {/* All Products View */}
      <div className="mt-12 pt-8 border-t">
        <h3 className="text-xl font-bold text-gray-900 mb-4">All Products</h3>
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4 gap-4">
          {products
            .sort((a, b) => a.price - b.price)
            .map((product, index) => (
              <ProductCard 
                key={`all-${index}`} 
                product={product}
                isCheapest={index === 0}
              />
            ))}
        </div>
      </div>
    </div>
  )
}

