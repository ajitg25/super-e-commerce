'use client'

import { Product } from '@/types/product'
import Image from 'next/image'

interface ProductCardProps {
  product: Product
  isCheapest?: boolean
}

export default function ProductCard({ product, isCheapest = false }: ProductCardProps) {
  const platformColors: Record<string, { bg: string; text: string; badge: string }> = {
    'Zepto': { bg: 'bg-purple-50', text: 'text-purple-700', badge: 'bg-purple-100' },
    'Swiggy Instamart': { bg: 'bg-orange-50', text: 'text-orange-700', badge: 'bg-orange-100' },
    'Blinkit': { bg: 'bg-yellow-50', text: 'text-yellow-700', badge: 'bg-yellow-100' },
  }

  const colors = platformColors[product.platform] || { 
    bg: 'bg-gray-50', 
    text: 'text-gray-700', 
    badge: 'bg-gray-100' 
  }

  return (
    <div className={`relative rounded-xl border-2 ${isCheapest ? 'border-green-400 shadow-lg' : 'border-gray-200'} bg-white overflow-hidden hover:shadow-xl transition-all duration-200 hover:-translate-y-1`}>
      {/* Cheapest Badge */}
      {isCheapest && (
        <div className="absolute top-0 right-0 z-10">
          <div className="bg-green-500 text-white px-3 py-1 rounded-bl-lg text-xs font-bold">
            🏆 BEST PRICE
          </div>
        </div>
      )}

      {/* Discount Badge */}
      {product.discount && (
        <div className="absolute top-3 left-3 z-10">
          <span className="px-2 py-1 bg-red-500 text-white rounded-md text-xs font-bold">
            {product.discount}
          </span>
        </div>
      )}

      {/* Product Image */}
      <div className="relative h-40 bg-gray-50 flex items-center justify-center">
        <Image
          src={product.image_url || 'https://via.placeholder.com/200'}
          alt={product.name}
          width={160}
          height={160}
          className="object-contain"
        />
      </div>

      {/* Product Details */}
      <div className="p-4">
        {/* Platform Badge */}
        <div className="mb-2">
          <span className={`inline-block px-2 py-1 ${colors.badge} ${colors.text} rounded-md text-xs font-medium`}>
            {product.platform}
          </span>
        </div>

        {/* Product Name */}
        <h3 className="font-semibold text-gray-900 text-sm mb-2 line-clamp-2 min-h-[2.5rem]">
          {product.name}
        </h3>

        {/* Price */}
        <div className="flex items-baseline gap-2">
          <span className="text-2xl font-bold text-gray-900">
            ₹{product.price}
          </span>
          {product.original_price && product.original_price > product.price && (
            <span className="text-sm text-gray-500 line-through">
              ₹{product.original_price}
            </span>
          )}
        </div>

        {/* Stock Status */}
        <div className="mt-3 flex items-center gap-2">
          <div className={`h-2 w-2 rounded-full ${product.in_stock ? 'bg-green-500' : 'bg-red-500'}`} />
          <span className={`text-xs ${product.in_stock ? 'text-green-600' : 'text-red-600'}`}>
            {product.in_stock ? 'In Stock' : 'Out of Stock'}
          </span>
        </div>

        {/* View Button */}
        <a
          href={product.product_url}
          target="_blank"
          rel="noopener noreferrer"
          className={`mt-4 block w-full text-center py-2 ${colors.bg} ${colors.text} rounded-lg font-medium hover:opacity-80 transition-opacity text-sm`}
        >
          View on {product.platform}
        </a>
      </div>
    </div>
  )
}

