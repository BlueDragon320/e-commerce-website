"""
seed.py — Populate Noise E-Commerce site catalog with 16+ Noise electronics,
realistic specs in INR, battery life, ANC, ratings, and mock orders.
"""
from datetime import datetime, timedelta, timezone
import random
from slugify import slugify
from app import create_app, db
from app.models import Product, Order, OrderItem, CartItem

def seed():
    app = create_app('development')
    with app.app_context():
        print("🌱 Seeding Noise E-Commerce Database...")
        db.drop_all()
        db.create_all()

        products_data = [
            # 1. Flagship Smartwatch
            {
                "name": "Noise ColorFit Ultra 3",
                "category": "Smartwatches",
                "price": 2999.0,
                "original_price": 7999.0,
                "battery_life": 168.0,  # 7 days
                "anc": False,
                "rating": 4.5,
                "review_count": 1840,
                "is_featured": True,
                "in_stock": True,
                "image_url": "https://www.gonoise.com/cdn/shop/files/NoiseColorFitUltra3-BlackEliteEdition_1_grande.png?v=1695122129",
                "description": "Premium 1.96'' AMOLED display smartwatch with Tru Sync Bluetooth calling, functional crown, and 100+ sports modes.",
                "specs": {
                    "Display": "1.96'' AMOLED (410x502)",
                    "Calling": "Bluetooth Tru Sync v5.3",
                    "Battery": "Up to 7 days (168 hours)",
                    "Water Resistance": "IP68 Water Resistant",
                    "Health Tracking": "24/7 Heart Rate, SpO2, Sleep Tracker"
                }
            },
            # 2. AMOLED Metallic Smartwatch
            {
                "name": "NoiseFit Halo",
                "category": "Smartwatches",
                "price": 2499.0,
                "original_price": 6999.0,
                "battery_life": 168.0,
                "anc": False,
                "rating": 4.4,
                "review_count": 1420,
                "is_featured": True,
                "in_stock": True,
                "image_url": "https://www.gonoise.com/cdn/shop/files/1_1_b18f77db-5fef-4698-9902-a48fec2b8efa_grande.png?v=1704963291",
                "description": "Round dial 1.43'' AMOLED smartwatch with premium metallic build, always-on display, and intelligent gesture control.",
                "specs": {
                    "Display": "1.43'' Round AMOLED",
                    "Casing": "Metallic Finish Alloy",
                    "Battery": "7 days typical usage",
                    "Voice Assistant": "AI Voice Assistant support",
                    "Sensors": "Heart Rate, Blood Oxygen, Stress Level"
                }
            },
            # 3. Budget Bestseller Smartwatch
            {
                "name": "Noise ColorFit Icon 2",
                "category": "Smartwatches",
                "price": 1499.0,
                "original_price": 4999.0,
                "battery_life": 120.0,  # 5 days
                "anc": False,
                "rating": 4.2,
                "review_count": 2890,
                "is_featured": False,
                "in_stock": True,
                "image_url": "https://www.gonoise.com/cdn/shop/products/Icon2-5_grande.png?v=1681610912",
                "description": "Vibrant 1.8'' LCD display with clear Bluetooth calling, built-in games, and 60+ sports tracking modes.",
                "specs": {
                    "Display": "1.8'' TFT LCD 500 nits",
                    "Battery": "5 days (120 hours)",
                    "Waterproof": "IP67 dust and water resistant",
                    "Special": "Built-in mini arcade games"
                }
            },
            # 4. Premium AMOLED Digital Crown
            {
                "name": "Noise ColorFit Pro 4 Alpha",
                "category": "Smartwatches",
                "price": 3499.0,
                "original_price": 8999.0,
                "battery_life": 168.0,
                "anc": False,
                "rating": 4.6,
                "review_count": 920,
                "is_featured": True,
                "in_stock": True,
                "image_url": "https://cdn.shopify.com/s/files/1/0997/6284/products/1_0ba84c50-3527-4c98-b643-f3f4f3075c27.png?v=1686911647",
                "description": "Flagship 1.78'' AMOLED smartwatch with 60Hz refresh rate, digital rotary crown, and palm-to-turn-off display.",
                "specs": {
                    "Display": "1.78'' AMOLED 60Hz",
                    "Crown": "Fully functional digital crown",
                    "Battery": "7 days battery life",
                    "Sensors": "Optical Heart Rate, Accel, SpO2"
                }
            },
            # 5. Women's Luxury Smartwatch
            {
                "name": "Noise Diva Smartwatch",
                "category": "Smartwatches",
                "price": 2999.0,
                "original_price": 5999.0,
                "battery_life": 96.0,  # 4 days
                "anc": False,
                "rating": 4.4,
                "review_count": 640,
                "is_featured": False,
                "in_stock": True,
                "image_url": "https://cdn.shopify.com/s/files/1/0997/6284/files/Artboard19_result_5250da54-389e-4afa-a440-870f0bae2459.webp?v=1776673795",
                "description": "Diamond-cut decorative bezel smartwatch with 1.1'' AMOLED display, mesh straps, and dedicated female cycle tracking.",
                "specs": {
                    "Display": "1.1'' AMOLED Diamond Cut",
                    "Strap": "Milanese Metal Mesh",
                    "Battery": "4 days (96 hours)",
                    "Health": "Female cycle tracker, Heart Rate"
                }
            },
            # 6. Ultra Budget Earbuds
            {
                "name": "Noise Buds VS102",
                "category": "Wireless Earbuds",
                "price": 1099.0,
                "original_price": 2999.0,
                "battery_life": 50.0,
                "anc": False,
                "rating": 4.1,
                "review_count": 3520,
                "is_featured": True,
                "in_stock": True,
                "image_url": "https://cdn.shopify.com/s/files/1/0997/6284/files/1_9e839f18-7b82-4b71-ab98-471982ca91ef.png?v=1682439948",
                "description": "Ergonomic Flybird design earbuds with 50-hour continuous playback, 11mm dynamic drivers, and Type-C fast charging.",
                "specs": {
                    "Playtime": "50 Hours total playback",
                    "Drivers": "11mm Dynamic Bass Drivers",
                    "Fast Charge": "10 mins charge = 120 mins playtime",
                    "Resistance": "IPX5 Water Resistant"
                }
            },
            # 7. Long Playtime Quad Mic Earbuds
            {
                "name": "Noise Buds VS404",
                "category": "Wireless Earbuds",
                "price": 1299.0,
                "original_price": 3499.0,
                "battery_life": 45.0,
                "anc": False,
                "rating": 4.3,
                "review_count": 2180,
                "is_featured": True,
                "in_stock": True,
                "image_url": "https://www.gonoise.com/cdn/shop/files/image_2023_09_19T10_11_28_596Z_grande.png?v=1695119844",
                "description": "Quad Mic Environmental Noise Cancellation (ENC) wireless earbuds with 3 EQ modes and ultra-clear voice calls.",
                "specs": {
                    "Playtime": "45 Hours battery life",
                    "Microphones": "Quad Mic ENC System",
                    "Latency": "HyperSync Low Latency",
                    "Modes": "Bass, Balanced, and Vocal EQ"
                }
            },
            # 8. Flagship ANC Earbuds
            {
                "name": "Noise Air Buds Pro 2 with ANC",
                "category": "Wireless Earbuds",
                "price": 2499.0,
                "original_price": 6999.0,
                "battery_life": 40.0,
                "anc": True,
                "rating": 4.5,
                "review_count": 1650,
                "is_featured": True,
                "in_stock": True,
                "image_url": "https://cdn.shopify.com/s/files/1/0997/6284/files/3.74_copy_result.webp?v=1744177541",
                "description": "Active Noise Cancellation up to 40dB with Transparency mode, 10mm drivers, and precision dual-mic calling algorithms.",
                "specs": {
                    "ANC Depth": "Up to -40dB Hybrid ANC",
                    "Playtime": "40 Hours with Charging Case",
                    "Transparency Mode": "Supported ambient awareness",
                    "Drivers": "10mm Titanium Composite"
                }
            },
            # 9. Gaming Earbuds with RGB
            {
                "name": "Noise Buds Combat",
                "category": "Wireless Earbuds",
                "price": 1399.0,
                "original_price": 3999.0,
                "battery_life": 45.0,
                "anc": False,
                "rating": 4.2,
                "review_count": 1120,
                "is_featured": False,
                "in_stock": True,
                "image_url": "https://cdn.shopify.com/s/files/1/0997/6284/products/Black-Combat-Carousel-500x500-1.png?v=1673874381",
                "description": "Dedicated gaming earbuds with 45ms ultra-low latency, breathing RGB lights, and 13mm speaker drivers.",
                "specs": {
                    "Gaming Latency": "45ms Ultra-low gaming latency",
                    "Lighting": "Breathing RGB LED on case & pods",
                    "Playtime": "45 Hours total playtime",
                    "Drivers": "13mm deep bass drivers"
                }
            },
            # 10. Compact Classic Earbuds
            {
                "name": "Noise Buds VS201 V2",
                "category": "Wireless Earbuds",
                "price": 1199.0,
                "original_price": 2999.0,
                "battery_life": 36.0,
                "anc": False,
                "rating": 4.0,
                "review_count": 1890,
                "is_featured": False,
                "in_stock": True,
                "image_url": "https://cdn.shopify.com/s/files/1/0997/6284/products/b3.png?v=1627585394",
                "description": "Dual equalizer earbuds with full touch controls, lightweight fit, and Bluetooth 5.1 instant pairing.",
                "specs": {
                    "Playtime": "36 Hours playtime",
                    "Equalizer": "Dual EQ Modes (Bass / Normal)",
                    "Controls": "Full Touch Controls",
                    "Waterproof": "IPX4 splash resistant"
                }
            },
            # 11. Ultra Premium Studio ANC Earbuds
            {
                "name": "Noise Master Buds",
                "category": "Wireless Earbuds",
                "price": 3999.0,
                "original_price": 9999.0,
                "battery_life": 48.0,
                "anc": True,
                "rating": 4.7,
                "review_count": 780,
                "is_featured": True,
                "in_stock": True,
                "image_url": "https://cdn.shopify.com/s/files/1/0997/6284/files/Artboard9_result_e8b91d73-7a1a-4375-a0ce-f6a825fad7e2.webp?v=1773898750",
                "description": "Audiophile grade Hi-Res wireless audio earbuds with 45dB Active Noise Cancellation and 6-mic studio voice processing.",
                "specs": {
                    "Audio Codec": "Hi-Res LDAC & AAC support",
                    "ANC": "45dB Adaptive Active Noise Cancellation",
                    "Mics": "6-Mic System with ENC & Wind Shield",
                    "Battery": "48 Hours playtime (wireless charging)"
                }
            },
            # 12. Open-Ear Audio Pods
            # NOTE: order of these three (Pure Pods, Tune Charge, Flair XL) must match
            # the engine's seed/sync so product ids line up across both databases.
            {
                "name": "Noise Pure Pods",
                "category": "Wireless Earbuds",
                "price": 2999.0,
                "original_price": 6999.0,
                "battery_life": 80.0,
                "anc": False,
                "rating": 4.3,
                "review_count": 860,
                "is_featured": True,
                "in_stock": True,
                "image_url": "https://cdn.shopify.com/s/files/1/0997/6284/files/5_78ab6c3d-0bf3-495b-9580-c640e5cf459d.webp?v=1720444316",
                "description": "Revolutionary AirWave technology open-ear wireless pods for zero ear fatigue, natural ambient listening, and 80h battery.",
                "specs": {
                    "Technology": "AirWave Open-Ear Sound Diffusion",
                    "Comfort": "Zero in-ear pressure earhooks",
                    "Battery": "80 Hours total playtime with dock",
                    "Calls": "Quad Mic directional ENC"
                }
            },
            # 13. Wireless Neckband
            {
                "name": "Noise Tune Charge",
                "category": "Neckbands",
                "price": 999.0,
                "original_price": 2499.0,
                "battery_life": 35.0,
                "anc": False,
                "rating": 4.2,
                "review_count": 2740,
                "is_featured": False,
                "in_stock": True,
                "image_url": "https://cdn.shopify.com/s/files/1/0997/6284/products/Artboard1_f25c5842-36c2-4588-a9b3-f6482b5e28c1.png?v=1627585694",
                "description": "Wireless magnetic neckband with dedicated bass booster button, Qualcomm chipset, and 35 hours battery life.",
                "specs": {
                    "Playtime": "35 Hours continuous playback",
                    "Bass Booster": "Dedicated physical bass booster switch",
                    "Charging": "Type-C Fast Charging",
                    "Magnetic Earbuds": "Magnetic clip lock on buds"
                }
            },
            # 14. Marathon Battery Neckband
            {
                "name": "Noise Flair XL",
                "category": "Neckbands",
                "price": 1299.0,
                "original_price": 3999.0,
                "battery_life": 80.0,
                "anc": False,
                "rating": 4.4,
                "review_count": 1390,
                "is_featured": True,
                "in_stock": True,
                "image_url": "https://cdn.shopify.com/s/files/1/0997/6284/products/2.1699.png?v=1656585389",
                "description": "Marathon battery neckband delivering up to 80 hours playtime, environmental noise cancellation, and vibration call alerts.",
                "specs": {
                    "Battery": "Huge 80 Hours non-stop playtime",
                    "Vibration": "Built-in incoming call vibration alert",
                    "Fast Charge": "10 mins charge = 15 hours playback",
                    "Drivers": "10mm Titanium-coated drivers"
                }
            },
            # 15. Wireless Over-Ear Headphones
            {
                "name": "Noise Two Wireless Headphones",
                "category": "Headphones",
                "price": 1799.0,
                "original_price": 4999.0,
                "battery_life": 50.0,
                "anc": False,
                "rating": 4.2,
                "review_count": 690,
                "is_featured": False,
                "in_stock": True,
                "image_url": "https://cdn.shopify.com/s/files/1/0997/6284/files/1_3941f406-f4ff-4692-8ef4-6719497a0f56.webp?v=1720759157",
                "description": "Ergonomic foldable over-ear headphones with 40mm drivers, dual pairing capability, and plush protein leather earcups.",
                "specs": {
                    "Drivers": "40mm High Definition Drivers",
                    "Playtime": "50 Hours battery reserve",
                    "Connectivity": "Bluetooth 5.3 + 3.5mm AUX Backup",
                    "Form Factor": "Foldable compact design"
                }
            },
            # 16. Smart Audio Sunglasses
            {
                "name": "Noise i1 Smart Glasses",
                "category": "Smart Eyewear",
                "price": 4999.0,
                "original_price": 9999.0,
                "battery_life": 9.0,
                "anc": False,
                "rating": 4.1,
                "review_count": 420,
                "is_featured": True,
                "in_stock": True,
                "image_url": "https://cdn.shopify.com/s/files/1/0997/6284/products/S1_57e9472f-ddeb-4b8d-b74c-2ef1bf551ab1.png?v=1682400943",
                "description": "Cutting edge audio sunglasses with polarized UVA/UVB protection, open-ear directional sound, and Siri/Google voice control.",
                "specs": {
                    "Lenses": "Interchangeable Polarized UV400 Lenses",
                    "Audio": "Open-ear directional acoustic speakers",
                    "Playtime": "9 Hours audio playback on single charge",
                    "Controls": "Touch controls on temple stems"
                }
            },
            {
                "name": "Noise ColorFit Pro 5",
                "category": "Smartwatches",
                "price": 3299.0,
                "original_price": 7999.0,
                "battery_life": 168.0,
                "anc": False,
                "rating": 4.5,
                "review_count": 1420,
                "is_featured": True,
                "in_stock": True,
                "image_url": "https://www.gonoise.com/cdn/shop/files/NoiseColorFitUltra3-BlackEliteEdition_1_grande.png?v=1695122129",
                "description": "1.85'' AMOLED smartwatch with Bluetooth calling, 100+ sports modes and 7-day battery.",
                "specs": {"Display": "1.85'' AMOLED", "Calling": "Bluetooth v5.3", "Battery": "7 days", "Health": "HR, SpO2, Sleep"}
            },
            {
                "name": "Noise NoiseFit Force",
                "category": "Smartwatches",
                "price": 3999.0,
                "original_price": 8999.0,
                "battery_life": 240.0,
                "anc": False,
                "rating": 4.6,
                "review_count": 860,
                "is_featured": True,
                "in_stock": True,
                "image_url": "https://www.gonoise.com/cdn/shop/files/NoiseColorFitUltra3-BlackEliteEdition_1_grande.png?v=1695122129",
                "description": "Rugged outdoor smartwatch with 10-day battery, built-in GPS and military-grade durability.",
                "specs": {"Battery": "10 days (240h)", "GPS": "Built-in GPS", "Durability": "MIL-STD-810G", "Display": "1.96'' AMOLED"}
            },
            {
                "name": "Noise ColorFit Caliber 3",
                "category": "Smartwatches",
                "price": 1799.0,
                "original_price": 4999.0,
                "battery_life": 120.0,
                "anc": False,
                "rating": 4.2,
                "review_count": 2310,
                "is_featured": False,
                "in_stock": True,
                "image_url": "https://www.gonoise.com/cdn/shop/files/NoiseColorFitUltra3-BlackEliteEdition_1_grande.png?v=1695122129",
                "description": "Everyday smartwatch with large display, Bluetooth calling and 5-day battery life.",
                "specs": {"Display": "1.83'' HD", "Calling": "Bluetooth Calling", "Battery": "5 days", "Modes": "100 Sports Modes"}
            },
            {
                "name": "Noise Buds Xero",
                "category": "Wireless Earbuds",
                "price": 2199.0,
                "original_price": 4999.0,
                "battery_life": 40.0,
                "anc": True,
                "rating": 4.4,
                "review_count": 980,
                "is_featured": True,
                "in_stock": True,
                "image_url": "https://cdn.shopify.com/s/files/1/0997/6284/files/3.74_copy_result.webp?v=1744177541",
                "description": "Hybrid ANC earbuds with quad-mic ENC, 40h playtime and ultra-low latency gaming mode.",
                "specs": {"ANC": "32dB Hybrid ANC", "Battery": "40 Hours", "Mics": "Quad-Mic ENC", "Latency": "45ms Low-Latency"}
            },
            {
                "name": "Noise Buds Connect",
                "category": "Wireless Earbuds",
                "price": 899.0,
                "original_price": 1999.0,
                "battery_life": 30.0,
                "anc": False,
                "rating": 4.0,
                "review_count": 4120,
                "is_featured": False,
                "in_stock": True,
                "image_url": "https://cdn.shopify.com/s/files/1/0997/6284/files/3.74_copy_result.webp?v=1744177541",
                "description": "Budget TWS earbuds with 30h playtime, 10mm drivers and Instacharge fast charging.",
                "specs": {"Battery": "30 Hours", "Drivers": "10mm Bass", "Charging": "Instacharge", "Latency": "Low Latency"}
            },
            {
                "name": "Noise Buds N1",
                "category": "Wireless Earbuds",
                "price": 1599.0,
                "original_price": 3499.0,
                "battery_life": 42.0,
                "anc": True,
                "rating": 4.3,
                "review_count": 1560,
                "is_featured": False,
                "in_stock": True,
                "image_url": "https://cdn.shopify.com/s/files/1/0997/6284/files/3.74_copy_result.webp?v=1744177541",
                "description": "ANC earbuds with 42h playtime, Hyper Sync Bluetooth and sweat resistance.",
                "specs": {"ANC": "Active Noise Cancellation", "Battery": "42 Hours", "Bluetooth": "Hyper Sync v5.3", "Rating": "IPX5"}
            },
            {
                "name": "Noise Nerve Pro",
                "category": "Neckbands",
                "price": 1099.0,
                "original_price": 2499.0,
                "battery_life": 40.0,
                "anc": False,
                "rating": 4.2,
                "review_count": 1890,
                "is_featured": False,
                "in_stock": True,
                "image_url": "https://cdn.shopify.com/s/files/1/0997/6284/products/2.1699.png?v=1656585389",
                "description": "Gaming neckband with 40h playtime, dual pairing and 11.2mm bass drivers.",
                "specs": {"Battery": "40 Hours", "Drivers": "11.2mm", "Pairing": "Dual Device", "Latency": "Low Latency"}
            },
            {
                "name": "Noise Sense",
                "category": "Neckbands",
                "price": 799.0,
                "original_price": 1999.0,
                "battery_life": 30.0,
                "anc": False,
                "rating": 4.0,
                "review_count": 2640,
                "is_featured": False,
                "in_stock": True,
                "image_url": "https://cdn.shopify.com/s/files/1/0997/6284/products/2.1699.png?v=1656585389",
                "description": "Lightweight neckband with magnetic earbuds, 30h playtime and fast charging.",
                "specs": {"Battery": "30 Hours", "Earbuds": "Magnetic", "Charging": "Type-C Fast", "Calls": "ENC Mic"}
            },
            {
                "name": "Noise Tune Active",
                "category": "Neckbands",
                "price": 1199.0,
                "original_price": 2999.0,
                "battery_life": 50.0,
                "anc": True,
                "rating": 4.3,
                "review_count": 1210,
                "is_featured": True,
                "in_stock": True,
                "image_url": "https://cdn.shopify.com/s/files/1/0997/6284/products/2.1699.png?v=1656585389",
                "description": "ANC neckband with 50h playtime, environmental noise cancellation and bass boost.",
                "specs": {"ANC": "Hybrid ANC", "Battery": "50 Hours", "Bass": "Bass Boost Button", "Calls": "ENC"}
            },
            {
                "name": "Noise Flair Pro",
                "category": "Neckbands",
                "price": 1499.0,
                "original_price": 3499.0,
                "battery_life": 100.0,
                "anc": False,
                "rating": 4.4,
                "review_count": 760,
                "is_featured": True,
                "in_stock": True,
                "image_url": "https://cdn.shopify.com/s/files/1/0997/6284/products/2.1699.png?v=1656585389",
                "description": "Marathon neckband with 100h playtime, vibration alerts and titanium drivers.",
                "specs": {"Battery": "100 Hours", "Alerts": "Vibration", "Drivers": "Titanium", "Charge": "10min=20h"}
            },
            {
                "name": "Noise Comfort Neckband",
                "category": "Neckbands",
                "price": 699.0,
                "original_price": 1799.0,
                "battery_life": 24.0,
                "anc": False,
                "rating": 3.9,
                "review_count": 3380,
                "is_featured": False,
                "in_stock": True,
                "image_url": "https://cdn.shopify.com/s/files/1/0997/6284/products/2.1699.png?v=1656585389",
                "description": "Entry neckband with 24h playtime, ergonomic fit and magnetic buds.",
                "specs": {"Battery": "24 Hours", "Fit": "Ergonomic", "Earbuds": "Magnetic", "Calls": "HD Mic"}
            },
            {
                "name": "Noise Tune Max",
                "category": "Neckbands",
                "price": 1299.0,
                "original_price": 2999.0,
                "battery_life": 60.0,
                "anc": True,
                "rating": 4.1,
                "review_count": 990,
                "is_featured": False,
                "in_stock": True,
                "image_url": "https://cdn.shopify.com/s/files/1/0997/6284/products/2.1699.png?v=1656585389",
                "description": "ANC neckband with 60h playtime, dedicated bass switch and Type-C charging.",
                "specs": {"ANC": "ENC + ANC", "Battery": "60 Hours", "Bass": "Bass Switch", "Charging": "Type-C"}
            },
            {
                "name": "Noise One Over-Ear",
                "category": "Headphones",
                "price": 2499.0,
                "original_price": 5999.0,
                "battery_life": 60.0,
                "anc": True,
                "rating": 4.3,
                "review_count": 640,
                "is_featured": True,
                "in_stock": True,
                "image_url": "https://cdn.shopify.com/s/files/1/0997/6284/files/1_3941f406-f4ff-4692-8ef4-6719497a0f56.webp?v=1720759157",
                "description": "Over-ear ANC headphones with 60h playtime, plush memory-foam cushions and dual pairing.",
                "specs": {"ANC": "Active Noise Cancellation", "Battery": "60 Hours", "Cushions": "Memory Foam", "Pairing": "Dual Device"}
            },
            {
                "name": "Noise Three Wireless",
                "category": "Headphones",
                "price": 2999.0,
                "original_price": 6999.0,
                "battery_life": 70.0,
                "anc": True,
                "rating": 4.5,
                "review_count": 520,
                "is_featured": True,
                "in_stock": True,
                "image_url": "https://cdn.shopify.com/s/files/1/0997/6284/files/1_3941f406-f4ff-4692-8ef4-6719497a0f56.webp?v=1720759157",
                "description": "Premium over-ear headphones with 70h playtime, 40mm drivers and Hybrid ANC.",
                "specs": {"ANC": "Hybrid ANC", "Battery": "70 Hours", "Drivers": "40mm", "Codec": "AAC/SBC"}
            },
            {
                "name": "Noise Defy",
                "category": "Headphones",
                "price": 1999.0,
                "original_price": 4499.0,
                "battery_life": 50.0,
                "anc": False,
                "rating": 4.1,
                "review_count": 880,
                "is_featured": False,
                "in_stock": True,
                "image_url": "https://cdn.shopify.com/s/files/1/0997/6284/files/1_3941f406-f4ff-4692-8ef4-6719497a0f56.webp?v=1720759157",
                "description": "On-ear wireless headphones with 50h playtime and deep bass tuning.",
                "specs": {"Battery": "50 Hours", "Type": "On-Ear", "Bass": "Deep Bass", "Calls": "ENC Mic"}
            },
            {
                "name": "Noise Elan",
                "category": "Headphones",
                "price": 1699.0,
                "original_price": 3999.0,
                "battery_life": 40.0,
                "anc": False,
                "rating": 4.0,
                "review_count": 1150,
                "is_featured": False,
                "in_stock": True,
                "image_url": "https://cdn.shopify.com/s/files/1/0997/6284/files/1_3941f406-f4ff-4692-8ef4-6719497a0f56.webp?v=1720759157",
                "description": "Lightweight wireless headphones with 40h playtime and foldable design.",
                "specs": {"Battery": "40 Hours", "Design": "Foldable", "Weight": "Lightweight", "Charging": "Type-C"}
            },
            {
                "name": "Noise Guru ANC",
                "category": "Headphones",
                "price": 3499.0,
                "original_price": 7999.0,
                "battery_life": 80.0,
                "anc": True,
                "rating": 4.6,
                "review_count": 410,
                "is_featured": True,
                "in_stock": True,
                "image_url": "https://cdn.shopify.com/s/files/1/0997/6284/files/1_3941f406-f4ff-4692-8ef4-6719497a0f56.webp?v=1720759157",
                "description": "Flagship ANC headphones with 80h playtime, adaptive ANC and Hi-Res audio.",
                "specs": {"ANC": "Adaptive 40dB", "Battery": "80 Hours", "Audio": "Hi-Res", "Drivers": "40mm Titanium"}
            },
            {
                "name": "Noise Airwave",
                "category": "Headphones",
                "price": 1499.0,
                "original_price": 3499.0,
                "battery_life": 45.0,
                "anc": False,
                "rating": 4.0,
                "review_count": 1020,
                "is_featured": False,
                "in_stock": True,
                "image_url": "https://cdn.shopify.com/s/files/1/0997/6284/files/1_3941f406-f4ff-4692-8ef4-6719497a0f56.webp?v=1720759157",
                "description": "Entry over-ear headphones with 45h playtime and bold bass.",
                "specs": {"Battery": "45 Hours", "Bass": "Bold Bass", "Type": "Over-Ear", "Calls": "HD Mic"}
            },
            {
                "name": "Noise Pulse Headphones",
                "category": "Headphones",
                "price": 1899.0,
                "original_price": 4299.0,
                "battery_life": 50.0,
                "anc": False,
                "rating": 4.2,
                "review_count": 730,
                "is_featured": False,
                "in_stock": True,
                "image_url": "https://cdn.shopify.com/s/files/1/0997/6284/files/1_3941f406-f4ff-4692-8ef4-6719497a0f56.webp?v=1720759157",
                "description": "Wireless headphones with 50h playtime, Type-C fast charge and ergonomic headband.",
                "specs": {"Battery": "50 Hours", "Charge": "Type-C Fast", "Headband": "Ergonomic", "Codec": "SBC"}
            },
            {
                "name": "Noise i7 Smart Glasses",
                "category": "Smart Eyewear",
                "price": 5999.0,
                "original_price": 9999.0,
                "battery_life": 10.0,
                "anc": False,
                "rating": 4.3,
                "review_count": 320,
                "is_featured": True,
                "in_stock": True,
                "image_url": "https://cdn.shopify.com/s/files/1/0997/6284/products/S1_57e9472f-ddeb-4b8d-b74c-2ef1bf551ab1.png?v=1682400943",
                "description": "Audio smart glasses with open-ear speakers, 10h playtime and UV protection.",
                "specs": {"Audio": "Open-Ear Speakers", "Battery": "10 Hours", "Lens": "UV Protection", "Calls": "Dual Mic"}
            },
            {
                "name": "Noise Avatar Eyewear",
                "category": "Smart Eyewear",
                "price": 4499.0,
                "original_price": 7999.0,
                "battery_life": 8.0,
                "anc": False,
                "rating": 4.0,
                "review_count": 280,
                "is_featured": False,
                "in_stock": True,
                "image_url": "https://cdn.shopify.com/s/files/1/0997/6284/products/S1_57e9472f-ddeb-4b8d-b74c-2ef1bf551ab1.png?v=1682400943",
                "description": "Lightweight audio eyewear with 8h playtime and quick-charge case.",
                "specs": {"Audio": "Directional Audio", "Battery": "8 Hours", "Weight": "Lightweight", "Case": "Quick Charge"}
            },
            {
                "name": "Noise i1 Pro Glasses",
                "category": "Smart Eyewear",
                "price": 6999.0,
                "original_price": 11999.0,
                "battery_life": 12.0,
                "anc": False,
                "rating": 4.4,
                "review_count": 190,
                "is_featured": True,
                "in_stock": True,
                "image_url": "https://cdn.shopify.com/s/files/1/0997/6284/products/S1_57e9472f-ddeb-4b8d-b74c-2ef1bf551ab1.png?v=1682400943",
                "description": "Premium audio glasses with 12h playtime, polarized lens and touch controls.",
                "specs": {"Audio": "Hi-Fi Open-Ear", "Battery": "12 Hours", "Lens": "Polarized", "Controls": "Touch"}
            },
        ]

        created_products = []
        for pdata in products_data:
            prod = Product(
                name=pdata['name'],
                slug=slugify(pdata['name']),
                category=pdata['category'],
                price=pdata['price'],
                original_price=pdata['original_price'],
                battery_life=pdata['battery_life'],
                anc=pdata['anc'],
                rating=pdata['rating'],
                review_count=pdata['review_count'],
                image_url=pdata['image_url'],
                description=pdata['description'],
                in_stock=pdata['in_stock'],
                is_featured=pdata['is_featured']
            )
            prod.specs = pdata['specs']
            db.session.add(prod)
            created_products.append(prod)

        db.session.commit()
        print(f"✅ Created {len(created_products)} Noise electronics products.")

        # Seed sample orders so Admin Dashboard has real metrics immediately
        print("📦 Seeding sample orders for Admin Dashboard...")
        sample_customers = [
            ("Aarav Sharma", "aarav.sharma@example.com", "Flat 402, Green Glen Layout, Bellandur, Bangalore - 560103"),
            ("Priya Nair", "priya.nair@example.com", "House 12, Anna Nagar West, Chennai - 600040"),
            ("Rohan Mehta", "rohan.mehta@example.com", "B-204, Lodha Splendora, Ghodbunder Rd, Thane, Mumbai - 400615"),
            ("Sneha Roy", "sneha.roy@example.com", "Sector 62, Noida, Uttar Pradesh - 201309"),
            ("Kavita Patel", "kavita.patel@example.com", "Vastrapur Lake Road, Ahmedabad - 380015"),
            ("Aditya Verma", "aditya.v@example.com", "Banjara Hills Road No 10, Hyderabad - 500034")
        ]

        for i, (name, email, addr) in enumerate(sample_customers, 1):
            chosen_prods = random.sample(created_products, k=random.randint(1, 3))
            subtotal = sum(p.price for p in chosen_prods)
            gst = round(subtotal * 0.18, 2)
            shipping = 0.0 if subtotal >= 999 else 99.0
            total = round(subtotal + gst + shipping, 2)

            order = Order(
                order_number=f"NOISE-{int(datetime.now(timezone.utc).timestamp()) - (i * 3600 * 6)}-{random.randint(1000, 9999)}",
                customer_name=name,
                customer_email=email,
                address=addr,
                subtotal=subtotal,
                shipping_fee=shipping,
                gst_amount=gst,
                total_amount=total,
                status=random.choice(['completed', 'completed', 'completed', 'processing']),
                created_at=datetime.now(timezone.utc) - timedelta(days=i * 2, hours=random.randint(1, 10))
            )
            db.session.add(order)
            db.session.flush()

            for p in chosen_prods:
                item = OrderItem(
                    order_id=order.id,
                    product_id=p.id,
                    quantity=1,
                    unit_price=p.price
                )
                db.session.add(item)

        db.session.commit()
        print(f"✅ Seeded {len(sample_customers)} realistic sample orders with line items.")
        print("🎉 Database seeding completed successfully!")

if __name__ == '__main__':
    seed()
