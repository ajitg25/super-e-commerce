"""
Smart mock data that returns relevant products based on search query
"""
from typing import List, Dict, Any


PRODUCT_DATABASE = {
    "milk": [
        {
            "name": "Amul Taaza Toned Fresh Milk",
            "price": 28.0,
            "original_price": 30.0,
            "discount": "7% OFF",
            "size": "500ml"
        },
        {
            "name": "Mother Dairy Full Cream Milk",
            "price": 33.0,
            "original_price": 36.0,
            "discount": "8% OFF",
            "size": "500ml"
        },
        {
            "name": "Amul Gold Full Cream Fresh Milk",
            "price": 32.0,
            "original_price": 35.0,
            "discount": "9% OFF",
            "size": "500ml"
        },
        {
            "name": "Nestle a+ Nourish Toned Milk",
            "price": 29.0,
            "original_price": 32.0,
            "discount": "9% OFF",
            "size": "500ml"
        },
        {
            "name": "Heritage Toned Milk",
            "price": 27.0,
            "original_price": 30.0,
            "discount": "10% OFF",
            "size": "500ml"
        },
        {
            "name": "Amul Taaza Toned Fresh Milk",
            "price": 56.0,
            "original_price": 62.0,
            "discount": "10% OFF",
            "size": "1L"
        },
        {
            "name": "Mother Dairy Full Cream Milk",
            "price": 66.0,
            "original_price": 72.0,
            "discount": "8% OFF",
            "size": "1L"
        },
    ],
    "paneer": [
        {
            "name": "Amul Fresh Paneer",
            "price": 90.0,
            "original_price": 100.0,
            "discount": "10% OFF",
            "size": "200g"
        },
        {
            "name": "Mother Dairy Fresh Paneer",
            "price": 95.0,
            "original_price": 105.0,
            "discount": "10% OFF",
            "size": "200g"
        },
        {
            "name": "Nanak Paneer",
            "price": 88.0,
            "original_price": 98.0,
            "discount": "10% OFF",
            "size": "200g"
        },
        {
            "name": "Amul Fresh Paneer",
            "price": 180.0,
            "original_price": 200.0,
            "discount": "10% OFF",
            "size": "1kg"
        },
        {
            "name": "Gowardhan Fresh Paneer",
            "price": 92.0,
            "original_price": 102.0,
            "discount": "10% OFF",
            "size": "200g"
        },
    ],
    "bread": [
        {
            "name": "Britannia Bread 100% Whole Wheat",
            "price": 35.0,
            "original_price": 40.0,
            "discount": "13% OFF",
            "size": "400g"
        },
        {
            "name": "Harvest Gold Bread White",
            "price": 30.0,
            "original_price": 35.0,
            "discount": "14% OFF",
            "size": "400g"
        },
        {
            "name": "Modern Bread Whole Wheat",
            "price": 32.0,
            "original_price": 38.0,
            "discount": "16% OFF",
            "size": "400g"
        },
        {
            "name": "Britannia Bread Milk",
            "price": 38.0,
            "original_price": 42.0,
            "discount": "10% OFF",
            "size": "400g"
        },
    ],
    "eggs": [
        {
            "name": "Farm Fresh Eggs Brown",
            "price": 78.0,
            "original_price": 85.0,
            "discount": "8% OFF",
            "size": "6 pcs"
        },
        {
            "name": "Keggs White Eggs",
            "price": 72.0,
            "original_price": 80.0,
            "discount": "10% OFF",
            "size": "6 pcs"
        },
        {
            "name": "Farm Fresh Eggs Brown",
            "price": 156.0,
            "original_price": 170.0,
            "discount": "8% OFF",
            "size": "12 pcs"
        },
        {
            "name": "Keggs White Eggs",
            "price": 144.0,
            "original_price": 160.0,
            "discount": "10% OFF",
            "size": "12 pcs"
        },
    ],
    "butter": [
        {
            "name": "Amul Butter Pasteurised",
            "price": 58.0,
            "original_price": 62.0,
            "discount": "6% OFF",
            "size": "100g"
        },
        {
            "name": "Mother Dairy Butter",
            "price": 60.0,
            "original_price": 65.0,
            "discount": "8% OFF",
            "size": "100g"
        },
        {
            "name": "Amul Butter Salted",
            "price": 250.0,
            "original_price": 270.0,
            "discount": "7% OFF",
            "size": "500g"
        },
    ],
    "yogurt": [
        {
            "name": "Amul Masti Dahi",
            "price": 35.0,
            "original_price": 38.0,
            "discount": "8% OFF",
            "size": "400g"
        },
        {
            "name": "Mother Dairy Dahi",
            "price": 32.0,
            "original_price": 36.0,
            "discount": "11% OFF",
            "size": "400g"
        },
        {
            "name": "Nestle a+ Slim Dahi",
            "price": 40.0,
            "original_price": 45.0,
            "discount": "11% OFF",
            "size": "400g"
        },
    ],
}

