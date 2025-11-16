export interface Product {
  name: string
  price: number
  original_price?: number | null
  image_url?: string | null
  product_url?: string | null
  platform: string
  in_stock: boolean
  discount?: string | null
}

export interface SearchResponse {
  query: string
  products: Product[]
  total_results: number
}

