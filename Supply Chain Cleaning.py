
import re
import numpy as np
import pandas as pd

SRC = "/mnt/user-data/uploads/supply_chain_data_20k.csv"
OUT = "/mnt/user-data/outputs/supply_chain_clean.csv"
PIVOT_OUT = "/mnt/user-data/outputs/supply_chain_pivot_summary.csv"

df = pd.read_csv(SRC)
print("Raw shape:", df.shape)


rename_map = {
    "Lead times": "order_lead_time_days",
    "Lead time": "supplier_lead_time_days",
    "Manufacturing lead time": "manufacturing_lead_time_days",
    "Shipping times": "shipping_time_days",
    "Costs": "transport_costs",
}
df = df.rename(columns=rename_map)
df.columns = [re.sub(r"\s+", "_", c.strip().lower()) for c in df.columns]
print("\nColumns:", df.columns.tolist())


cat_cols = ["product_type", "customer_demographics", "shipping_carriers",
            "supplier_name", "location", "inspection_results",
            "transportation_modes", "routes"]
for c in cat_cols:
    df[c] = df[c].astype("string").str.strip()        
df["sku"] = df["sku"].astype("string").str.strip().str.upper()

int_cols = ["availability", "number_of_products_sold", "stock_levels",
            "order_lead_time_days", "order_quantities", "shipping_time_days",
            "supplier_lead_time_days", "production_volumes",
            "manufacturing_lead_time_days"]
for c in int_cols:
    df[c] = pd.to_numeric(df[c], errors="coerce").astype("Int64")

float_cols = ["price", "revenue_generated", "shipping_costs",
              "manufacturing_costs", "defect_rates", "transport_costs"]
for c in float_cols:
    df[c] = pd.to_numeric(df[c], errors="coerce")

df["product_type"] = df["product_type"].str.title()


print("\nNulls per column:\n", df.isna().sum()[df.isna().sum() > 0])
print("Duplicate rows:", df.duplicated().sum())
print("Duplicate SKUs:", df["sku"].duplicated().sum())

before = len(df)
df = df.drop_duplicates().dropna(subset=["sku"])         
print("Rows removed (dups/null key):", before - len(df))


rules = {
    "price > 0":                       df["price"] > 0,
    "availability 0-100":              df["availability"].between(0, 100),
    "units sold >= 0":                 df["number_of_products_sold"] >= 0,
    "revenue >= 0":                    df["revenue_generated"] >= 0,
    "stock >= 0":                      df["stock_levels"] >= 0,
    "lead times >= 0":                 (df[["order_lead_time_days", "supplier_lead_time_days",
                                            "manufacturing_lead_time_days"]] >= 0).all(axis=1),
    "shipping time >= 0":              df["shipping_time_days"] >= 0,
    "defect rate 0-100":               df["defect_rates"].between(0, 100),
    "costs >= 0":                      (df[["shipping_costs", "manufacturing_costs",
                                            "transport_costs"]] >= 0).all(axis=1),
    "SKU format":                      df["sku"].str.match(r"^SKU\d+$"),
}
print("\nValidation (rows violating each rule):")
for name, ok in rules.items():
    print(f"  {name:<22} {(~ok).sum()}")

num = df.select_dtypes("number")
q1, q3 = num.quantile(.25), num.quantile(.75)
iqr = q3 - q1
print("Outliers (IQR) total:", int(((num < q1 - 1.5 * iqr) | (num > q3 + 1.5 * iqr)).sum().sum()))

df["_rev_gap"] = (df["revenue_generated"] - df["price"] * df["number_of_products_sold"]).abs()
mismatch = (df["_rev_gap"] > 0.01 * df["revenue_generated"]).mean()
print(f"Revenue != price*units_sold in {mismatch:.1%} of rows  (ملاحظة جودة، مش بنعدّلها)")
df = df.drop(columns="_rev_gap")



df["revenue_per_unit"] = (df["revenue_generated"] / df["number_of_products_sold"]).round(2)
df["total_lead_time_days"] = (df["supplier_lead_time_days"]
                              + df["manufacturing_lead_time_days"]
                              + df["shipping_time_days"])
df["total_unit_cost"] = (df["manufacturing_costs"] + df["shipping_costs"]).round(2)
df["gross_margin_per_unit"] = (df["price"] - df["total_unit_cost"]).round(2)

df["stock_status"] = pd.cut(df["stock_levels"], bins=[-1, 0, 20, 60, np.inf],
                            labels=["Out of Stock", "Low", "Medium", "High"]).astype("string")
df["price_band"] = pd.cut(df["price"], bins=[0, 25, 50, 75, np.inf],
                          labels=["Budget (<25)", "Mid (25-50)", "Upper (50-75)", "Premium (75+)"]).astype("string")
df["defect_level"] = pd.cut(df["defect_rates"], bins=[-0.01, 1, 3, np.inf],
                            labels=["Low (<=1%)", "Medium (1-3%)", "High (>3%)"]).astype("string")
df["is_inspected"] = (df["inspection_results"] != "Pending").astype(int)
df["inspection_passed"] = np.where(df["inspection_results"] == "Pass", 1,
                                   np.where(df["inspection_results"] == "Fail", 0, pd.NA))
df["inspection_passed"] = df["inspection_passed"].astype("Int64")

df["sku_number"] = df["sku"].str.extract(r"(\d+)").astype(int)

for c in ["price", "revenue_generated", "shipping_costs", "manufacturing_costs",
          "defect_rates", "transport_costs"]:
    df[c] = df[c].round(2)

pivot = pd.pivot_table(df, index="supplier_name", columns="product_type",
                       values="revenue_generated", aggfunc="sum", margins=True,
                       margins_name="Total").round(0)
pivot.to_csv(PIVOT_OUT)
print("\nRevenue by Supplier x Product type:\n", pivot)

cost_long = df.melt(id_vars=["sku", "product_type"],
                    value_vars=["manufacturing_costs", "shipping_costs", "transport_costs"],
                    var_name="cost_type", value_name="cost")
print("\nUnpivoted cost table shape:", cost_long.shape)

dim_supplier = df[["supplier_name", "location"]].drop_duplicates()
print("Supplier-Location combos:", len(dim_supplier))


df.to_csv(OUT, index=False)
print("\nClean shape:", df.shape)
print(df.dtypes)
print("Saved ->", OUT)
