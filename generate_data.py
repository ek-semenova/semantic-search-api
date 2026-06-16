import pandas as pd
import numpy as np

def generate_product_data(num_rows=100):
    np.random.seed(42)

    categories = [
        "Electronics", "Home & Kitchen", "Apparel", "Books",
        "Sports & Outdoors", "Beauty", "Toys & Games", "Automotive"
    ]

    product_names = [
        "Smart Watch", "Noise-Cancelling Headphones", "Espresso Machine",
        "Robot Vacuum", "Organic Cotton T-Shirt", "Yoga Mat",
        "Fantasy Novel", "Electric Kettle", "Bluetooth Speaker",
        "Weighted Blanket", "Air Fryer", "Gaming Mouse",
        "Reusable Water Bottle", "Skincare Serum", "Building Blocks Set",
        "Wireless Earbuds", "Desk Lamp", "Casual Denim Jacket",
        "Cookbook", "Hiking Backpack", "Lipstick Set", "Drone",
        "Smart Home Hub", "Blender", "Running Shoes", "Ebook Reader",
        "Coffee Grinder", "LED Strip Lights", "Garden Hose", "Dog Bed",
        "Velvet Armchair", "Cozy Throw Blanket", "Ceramic Mug", "Fleece Hoodie",
        "Portable Projector", "Digital Camera", "Ergonomic Office Chair",
        "Waterproof Bluetooth Speaker", "Resistance Bands", "Beginner's Telescope"
    ]

    descriptions = [
        "Advanced features, long battery life, health tracking.",
        "Immersive audio, active noise cancellation, comfortable over-ear design.",
        "Professional grade, perfect for coffee enthusiasts, easy to clean.",
        "Automated cleaning, smart navigation, pet-friendly.",
        "Soft and breathable fabric, eco-friendly, stylish fit.",
        "Non-slip surface, extra thick for comfort, durable material.",
        "Epic quest, magical world, captivating characters.",
        "Fast boiling, sleek design, automatic shut-off.",
        "Powerful sound, portable, waterproof for outdoor adventures.",
        "Therapeutic comfort, helps with sleep, soft cover.",
        "Healthy cooking, versatile, large capacity.",
        "Precision control, customizable buttons, RGB lighting.",
        "Leak-proof, insulated, eco-friendly.",
        "Anti-aging formula, hydrating, natural ingredients.",
        "Creative play, educational, durable plastic.",
        "Crystal clear sound, secure fit, compact charging case.",
        "Adjustable brightness, modern design, eye-caring light.",
        "Classic style, comfortable fit, versatile for everyday wear.",
        "Delicious recipes, easy to follow, inspiring photography.",
        "Lightweight, spacious, perfect for multi-day trips.",
        "Vibrant colors, long-lasting wear, moisturizing formula.",
        "4K camera, stable flight, ideal for aerial photography.",
        "Centralized control, voice assistant integration, compatible with many devices.",
        "High-speed motor, pulverizes ingredients, perfect for smoothies.",
        "Lightweight, supportive, ideal for marathon training.",
        "Glare-free screen, long battery life, thousands of books.",
        "Conical burr, consistent grind, adjustable settings.",
        "Mood lighting, remote control, easy installation.",
        "Flexible, kink-free, perfect for garden irrigation.",
        "Orthopedic support, machine washable cover, ultimate pet comfort.",
        "Luxurious seating, soft velvet upholstery, perfect for a cozy reading nook.",
        "Ultra-soft, warm, decorative for sofa or bed.",
        "Hand-crafted, microwave safe, unique design.",
        "Warm and soft, perfect for chilly evenings, breathable fabric.",
        "Portable entertainment, clear image, built-in speakers.",
        "High resolution, interchangeable lenses, professional quality.",
        "Adjustable height, lumbar support, breathable mesh.",
        "Robust, great for poolside, long battery life.",
        "Versatile for strength training, various resistance levels.",
        "Easy to set up, clear views of planets and stars, great for astronomy beginners."
    ]

    data = {
        'product_id': np.arange(1, num_rows + 1),
        'name': np.random.choice(product_names, num_rows, replace=True),
        'description': np.random.choice(descriptions, num_rows, replace=True),
        'category': np.random.choice(categories, num_rows, replace=True),
        'price': np.round(np.random.uniform(10.0, 1000.0, num_rows), 2)
    }

    df = pd.DataFrame(data)

    for i in range(num_rows):
        if 'Armchair' in df.loc[i, 'name'] and np.random.rand() < 0.7:
            df.loc[i, 'description'] = "Luxurious seating, soft velvet upholstery, perfect for a cozy reading nook. " + df.loc[i, 'description']
            df.loc[i, 'category'] = "Home & Kitchen"
        elif 'reading nook' in df.loc[i, 'description'] and 'Armchair' not in df.loc[i, 'name'] and np.random.rand() < 0.5:
            df.loc[i, 'name'] = np.random.choice(["Plush Lounge Chair", "Comfort Sofa Single", "Ergonomic Recliner"], 1)[0]
            df.loc[i, 'category'] = "Home & Kitchen"
        elif 'Smart' in df.loc[i, 'name'] and np.random.rand() < 0.6:
            df.loc[i, 'description'] = "Connects to your smart home, voice control compatible. " + df.loc[i, 'description']
            df.loc[i, 'category'] = "Electronics"

    df['product_id'] = range(1, len(df) + 1)
    return df

if __name__ == '__main__':
    df_products = generate_product_data(num_rows=150)
    df_products.to_csv('products.csv', index=False)
    print("Generated products.csv with 150 rows.")
