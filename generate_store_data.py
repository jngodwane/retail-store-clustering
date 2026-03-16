import pandas as pd
import numpy as np

np.random.seed(42)

n_stores = 120

store_ids = [f"S{str(i).zfill(3)}" for i in range(1, n_stores + 1)]
regions = np.random.choice(
    ["Western Cape", "Gauteng", "KwaZulu-Natal", "Eastern Cape", "Limpopo"],
    size=n_stores
)

store_type = np.random.choice(
    ["Urban", "Township", "Suburban", "Rural"],
    size=n_stores,
    p=[0.25, 0.25, 0.30, 0.20]
)

records = []

for i in range(n_stores):
    stype = store_type[i]

    if stype == "Urban":
        avg_sales = np.random.normal(180000, 20000)
        basket_size = np.random.normal(8.5, 1.0)
        customer_count = np.random.normal(22000, 3000)
        premium_mix = np.random.normal(0.40, 0.07)
        promo_response = np.random.normal(0.22, 0.05)
        stockout_rate = np.random.normal(0.06, 0.02)
    elif stype == "Township":
        avg_sales = np.random.normal(140000, 18000)
        basket_size = np.random.normal(10.5, 1.2)
        customer_count = np.random.normal(26000, 3500)
        premium_mix = np.random.normal(0.18, 0.05)
        promo_response = np.random.normal(0.42, 0.06)
        stockout_rate = np.random.normal(0.09, 0.02)
    elif stype == "Suburban":
        avg_sales = np.random.normal(160000, 17000)
        basket_size = np.random.normal(9.2, 1.1)
        customer_count = np.random.normal(21000, 2500)
        premium_mix = np.random.normal(0.30, 0.06)
        promo_response = np.random.normal(0.30, 0.05)
        stockout_rate = np.random.normal(0.07, 0.02)
    else:  # Rural
        avg_sales = np.random.normal(90000, 15000)
        basket_size = np.random.normal(11.5, 1.4)
        customer_count = np.random.normal(12000, 2200)
        premium_mix = np.random.normal(0.12, 0.04)
        promo_response = np.random.normal(0.36, 0.05)
        stockout_rate = np.random.normal(0.11, 0.03)

    records.append({
        "store_id": store_ids[i],
        "region": regions[i],
        "store_type": stype,
        "avg_monthly_sales": round(max(avg_sales, 20000), 2),
        "avg_basket_size": round(max(basket_size, 1), 2),
        "monthly_customer_count": int(max(customer_count, 1000)),
        "premium_product_mix": round(min(max(premium_mix, 0.01), 0.95), 3),
        "promo_response_rate": round(min(max(promo_response, 0.01), 0.95), 3),
        "stockout_rate": round(min(max(stockout_rate, 0.01), 0.95), 3),
    })

df = pd.DataFrame(records)
df.to_csv("store_clustering_data.csv", index=False)

print("Dataset created: store_clustering_data.csv")
print(df.head())