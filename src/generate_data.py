import pandas as pd
import numpy as np

np.random.seed(42)
n = 1000

df = pd.DataFrame({
    "customer_id": range(1, n+1),
    "tenure_months": np.random.randint(1, 72, n),
    "monthly_charges": np.round(np.random.uniform(20, 120, n), 2),
    "num_products": np.random.randint(1, 5, n),
    "has_tech_support": np.random.choice([0, 1], n),
    "contract_type": np.random.choice(["Month-to-Month", "One Year", "Two Year"], n, p=[0.5, 0.3, 0.2]),
    "payment_method": np.random.choice(["Credit Card", "Bank Transfer", "Electronic Check", "Mailed Check"], n),
    "num_complaints": np.random.randint(0, 6, n),
    "age": np.random.randint(18, 75, n),
    "gender": np.random.choice(["Male", "Female"], n),
})

churn_score = (
    - 0.03 * df["tenure_months"]
    + 0.015 * df["monthly_charges"]
    - 0.2 * df["num_products"]
    - 0.3 * df["has_tech_support"]
    + 0.5 * (df["contract_type"] == "Month-to-Month").astype(int)
    + 0.4 * df["num_complaints"]
    + np.random.normal(0, 0.5, n)
)

churn_prob = 1 / (1 + np.exp(-churn_score))
df["churn"] = (churn_prob > 0.5).astype(int)

df.to_csv("/home/claude/churn_prediction/data/telecom_churn.csv", index=False)
print(f"Dataset oluşturuldu: {n} müşteri, Churn oranı: {df['churn'].mean():.1%}")
