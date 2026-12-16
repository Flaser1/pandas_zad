

import pandas as pd
import numpy as np


df = pd.DataFrame({"amount": [120, 0, 250, 80]})

series = df["amount"]
print(type(series).__name__, series.shape)
print(type(df).__name__, df.shape)
print(df["amount"].to_list())


df = pd.DataFrame({"amount": [120, 0, 250, 80, 100]})

mask_high = df["amount"] >= 100
print(mask_high.to_list())
high_amounts = df[mask_high]
print(high_amounts.size)
print(high_amounts["amount"].sum())


df = pd.DataFrame({
    "country": pd.Series([" pl ", "de", None, "   ", " PL", "cz"], dtype="string"),
})

normalized_df = df["country"].str.strip().str.upper().replace("", "UNKNOWN").fillna("UNKNOWN")
normalized_df = normalized_df.to_frame()
unique = normalized_df["country"].loc[normalized_df["country"] != "UNKNOWN"].unique()
print(sorted(unique.tolist()))


df = pd.DataFrame({
    "amount_text": pd.Series(["120,50", " 0 ", "", None, "bad", "80.25"], dtype="string"),
})

normalized_amounts = df["amount_text"].copy()
normalized_amounts = normalized_amounts.str.replace(",", ".", regex=False)
numeric_amounts = pd.to_numeric(normalized_amounts, errors="coerce")
df["amount"] = numeric_amounts
mask = df["amount"].notna()

valid = df[mask]
invalid = df[~mask]
invalid = invalid[["amount_text"]]
print(valid)
print(invalid)


df = pd.DataFrame({"customer_id": [7, 2, 7, 9, 2, 7]})

mask = df["customer_id"].duplicated(keep=False)
print(mask)
print(df["customer_id"].nunique())

table = (df["customer_id"].value_counts().reset_index(name="occurrences")
    .sort_values(["occurrences", "customer_id"], ascending=[False, True]))
print(table)

unique_df = df.drop_duplicates(subset="customer_id", keep="first")
print(unique_df)


orders = pd.DataFrame([
    {"order_id": 1001, "customer_id": 1, "status": "paid", "amount_grosze": 12000, "country": "PL", "sales_month": "2026-01"},
    {"order_id": 1002, "customer_id": 2, "status": "pending", "amount_grosze": 8000, "country": "DE", "sales_month": "2026-01"},
    {"order_id": 1003, "customer_id": 1, "status": "paid", "amount_grosze": 25000, "country": "PL", "sales_month": "2026-01"},
    {"order_id": 1004, "customer_id": 3, "status": "cancelled", "amount_grosze": 5000, "country": "CZ", "sales_month": "2026-01"},
    {"order_id": 1005, "customer_id": 2, "status": "paid", "amount_grosze": 0, "country": "DE", "sales_month": "2026-02"},
    {"order_id": 1006, "customer_id": 4, "status": "paid", "amount_grosze": 30000, "country": "PL", "sales_month": "2026-02"},
    {"order_id": 1007, "customer_id": 99, "status": "paid", "amount_grosze": 7000, "country": "AT", "sales_month": "2026-02"},
    {"order_id": 1008, "customer_id": 3, "status": "paid", "amount_grosze": 15000, "country": "CZ", "sales_month": "2026-02"},
    {"order_id": 1009, "customer_id": 4, "status": "pending", "amount_grosze": 4000, "country": "PL", "sales_month": "2026-02"},
    {"order_id": 1010, "customer_id": 5, "status": "paid", "amount_grosze": 20000, "country": "DE", "sales_month": "2026-01"},
])

customers = pd.DataFrame([
    {"customer_id": 1, "customer_name": "Anna", "country": "PL", "channel": "ads"},
    {"customer_id": 2, "customer_name": "Ben", "country": "DE", "channel": "organic"},
    {"customer_id": 3, "customer_name": "Celia", "country": "CZ", "channel": "ads"},
    {"customer_id": 4, "customer_name": "Darek", "country": "PL", "channel": None},
    {"customer_id": 5, "customer_name": "Eva", "country": "DE", "channel": None},
    {"customer_id": 6, "customer_name": "Filip", "country": "PL", "channel": "organic"},
])


print(orders.shape)
print(orders.dtypes)
print(orders.head(3))
print(orders.tail(2))

blanks = customers.isna().sum()
print(blanks)

selected_orders_columns = orders[["country", "order_id", "amount_grosze"]].copy()
print(selected_orders_columns)

index_order_id = orders.copy()
index_order_id = index_order_id.set_index("order_id")
print(index_order_id.loc[1003])
print(index_order_id.loc[1003:1006, ["customer_id", "amount_grosze"]])

print(orders.head(3)[orders.columns[:2]])
print(orders.tail(1))
print(orders.iloc[0]["amount_grosze"])
print(orders.iloc[3]["amount_grosze"])


selected_orders = orders.loc[
    (orders["status"] == "paid") & (orders["country"].isin(["PL", "DE"])) & (orders["amount_grosze"] >= 10000)
    ].sort_values(["amount_grosze", "order_id"], ascending=[False, True])
print(selected_orders)


selected_paid_and_pending_orders = orders.loc[(orders["status"] == "pending") |
                                              (orders["status"] == "paid") & (orders["amount_grosze"] == 0)]
print(selected_paid_and_pending_orders)


orders_fee = orders.copy()
orders_fee["fee_grosze"] = np.where(orders_fee["status"] == "paid", 500, 0)
orders_fee["amount_with_fee_grosze"] = orders_fee["amount_grosze"] + orders_fee["fee_grosze"]
print(orders_fee[["order_id", "amount_grosze", "fee_grosze", "amount_with_fee_grosze"]])


segment = orders.copy()
segment["segment"] = np.select(
    [segment["amount_grosze"] >= 25000, segment["amount_grosze"] >= 10000],
    ["premium", "standard"],
    default="low",
)
print(segment[["order_id", "amount_grosze", "segment"]])


profiles = pd.DataFrame([
    {"customer_id": 1, "name": " Anna ", "country": " pl ", "email": " ANNA@EXAMPLE.COM "},
    {"customer_id": 2, "name": " BEN", "country": None, "email": None},
    {"customer_id": 3, "name": "Celia ", "country": "  ", "email": "   "},
])

profiles["name"] = profiles["name"].str.strip()
profiles["country"] = profiles["country"].str.strip().str.upper().fillna("UNKNOWN").replace("", "UNKNOWN")
profiles["email"] = profiles["email"].str.strip()

print(profiles)


raw = pd.DataFrame([
    {"row_id": 1, "amount_text": "120,50"},
    {"row_id": 2, "amount_text": "0"},
    {"row_id": 3, "amount_text": "bad"},
    {"row_id": 4, "amount_text": None},
    {"row_id": 5, "amount_text": " -5 "},
    {"row_id": 6, "amount_text": "  "},
])

numeric = pd.to_numeric(raw["amount_text"].str.replace(",", "."), errors="coerce")
clean = raw.loc[(numeric.notna()) & (np.isfinite(numeric)) & (numeric >= 0)]
rejected = raw.loc[(numeric.isna()) | (numeric < 0)]
print(clean)
print(rejected)


contacts = pd.DataFrame([
    {"customer_id": 1, "email": "anna@example.com"},
    {"customer_id": 2, "email": None},
    {"customer_id": 3, "email": ""},
    {"customer_id": 4, "email": "   "},
    {"customer_id": 5, "email": " ben@example.com "},
])

contacts_blanks = contacts.isna().sum()
print(contacts_blanks)

normalized_contacts = contacts
normalized_contacts["email"] = normalized_contacts["email"].str.strip().replace("", pd.NA)
with_email = normalized_contacts.loc[normalized_contacts["email"].notna()]
without_email = normalized_contacts.loc[normalized_contacts["email"].isna()]
print(len(with_email))
print(len(without_email))


repeated = pd.DataFrame([
    {"order_id": 1, "amount_grosze": 12000},
    {"order_id": 1, "amount_grosze": 12000},
    {"order_id": 1, "amount_grosze": 99900},
    {"order_id": 2, "amount_grosze": 5000},
])

mask_dup_full = repeated.duplicated()
mask_dup_order_id = repeated.duplicated(subset="order_id", keep="first")

without_identical_copy = repeated[~mask_dup_full]
print(without_identical_copy)
sorted_repeated = repeated.sort_values("amount_grosze", ascending=False, kind="stable")
mask_sorted_ordere_id = sorted_repeated.duplicated(subset="order_id", keep="first")
one_per_order_id = sorted_repeated[~mask_sorted_ordere_id]
print(one_per_order_id)


selected_columns = orders[["order_id", "country", "amount_grosze"]]
selected_columns = selected_columns.rename(
    columns={"order_id": "id",
             "country": "sales_country",
             "amount_grosze": "revenue_grosze"}
    ).sort_values(["sales_country", "revenue_grosze", "id"], ascending=[True, False, True]).reset_index(drop=True)
print(selected_columns)


paid_orders = orders.loc[orders["status"] == "paid"]
by_country = paid_orders.groupby("country", as_index=False).agg(
    orders_count=("order_id", "size"),
    customers_count=("customer_id", "nunique"),
    total_revenue_grosze=("amount_grosze", "sum"),
    average_order_grosze=("amount_grosze", "mean"),
    min_order_grosze=("amount_grosze", "min"),
    max_order_grosze=("amount_grosze", "max"),
).sort_values("country")
print(by_country)


selected_countries = (by_country[["country", "orders_count", "total_revenue_grosze"]].loc[
    (by_country["orders_count"] >= 2) & (by_country["total_revenue_grosze"] > 20000)]
                      .sort_values(["total_revenue_grosze", "country"], ascending=[False, True]))
print(selected_countries)


paid_orders["country_average_grosze"] = paid_orders.groupby("country")["amount_grosze"].transform("mean").round(2)
above_country_avg = paid_orders[["order_id", "country", "amount_grosze", "country_average_grosze"]].loc[
    paid_orders["amount_grosze"] > paid_orders["country_average_grosze"]]
print(above_country_avg)


paid_orders["country_total_grosze"] = paid_orders.groupby("country")["amount_grosze"].transform("sum")
paid_orders["revenue_share_pct"] = pd.Series(float("nan"), index=paid_orders.index)
positive_total = paid_orders["country_total_grosze"] > 0
paid_orders.loc[positive_total, "revenue_share_pct"] = (
    100 * paid_orders.loc[positive_total, "amount_grosze"] / paid_orders["country_total_grosze"].loc[positive_total]
)
print(paid_orders)

zero_orders = pd.DataFrame([
    {"order_id": 2000, "country": "CZ", "status": "paid", "amount_grosze": 0},
])
zero_orders["country_total_grosze"] = zero_orders.groupby("country")["amount_grosze"].transform("mean").round(2)
zero_orders["revenue_share_pct"] = pd.Series(float("nan"), index=paid_orders.index)
positive_total_zero_orders = zero_orders["country_total_grosze"]
zero_orders.loc[positive_total, "revenue_share_pct"] = (
    100 * zero_orders.loc[positive_total, "amount_grosze"] / zero_orders["country_total_grosze"].loc[positive_total]
)
print(zero_orders)


merged_orders = orders.merge(
    customers, on="customer_id", how="left", validate="many_to_one", suffixes=("_order", "_customer"))
print(merged_orders)


orders_keys = orders[["order_id", "customer_id"]]
customers_keys = customers["customer_id"]

left_merge_orders = orders_keys.merge(customers_keys, on="customer_id", how="left")
inner_merge_orders = orders_keys.merge(customers_keys, on="customer_id", how="inner")
right_merge_orders = orders_keys.merge(customers_keys, on="customer_id", how="right")
outer_merge_orders = orders_keys.merge(customers_keys, on="customer_id", how="outer")
print(len(left_merge_orders))
print(len(inner_merge_orders))
print(len(right_merge_orders))
print(len(outer_merge_orders))


orders_without_customers = orders.merge(
    customers_keys, on="customer_id", how="left_anti", validate="many_to_one"
    ).sort_values("order_id")
customers_without_orders = customers.merge(
    orders["customer_id"], on="customer_id", how="left_anti"
    ).sort_values("customer_id")
print(orders_without_customers)
print(customers_without_orders)


customer_copy = customers[customers["customer_id"] == 1].copy()
customers_bad = pd.concat([customers, customer_copy], ignore_index=True)
try:
    bad_merge = orders.merge(customers_bad, on="customer_id", how="left", validate="many_to_one")
except ValueError as exc:
    print(f"validate error: {exc}")


renamed_customers_copy = customers.copy()
renamed_customers_copy = renamed_customers_copy.rename(columns={"customer_id": "id"})
merged_renamed_customers = (orders.merge(
    renamed_customers_copy, left_on="customer_id", right_on="id", how="left", validate="many_to_one").drop(columns="id"))
merged_renamed_customers = merged_renamed_customers[["customer_id", "status", "amount_grosze", "customer_name"]]
print(merged_renamed_customers)


first_batch = pd.DataFrame([
    {"order_id": 201, "amount_grosze": 10000},
    {"order_id": 202, "amount_grosze": 0},
], index=[10, 11])

second_batch = pd.DataFrame([
    {"order_id": 203, "amount_grosze": 5000},
    {"order_id": 204, "amount_grosze": 8000},
], index=[10, 11])

batches = pd.concat([
    first_batch.assign(source_batch=1),
    second_batch.assign(source_batch=2)], ignore_index=True)
print(batches)


monthly_revenue_per_country = paid_orders.pivot_table(
    index="sales_month",
    columns="country",
    values="amount_grosze",
    aggfunc="sum",
    fill_value=0,
).sort_index(axis=0, ascending=True).sort_index(axis=1, ascending=True)
monthly_revenue_per_country["total_revenue_grosze"] = monthly_revenue_per_country.sum(axis=1)
print(monthly_revenue_per_country)

monthly_orders_count_per_country = paid_orders.pivot_table(
    index="sales_month",
    columns="country",
    values="order_id",
    aggfunc="size",
    fill_value=0,
).sort_index(axis=0, ascending=True).sort_index(axis=1, ascending=True)
print(monthly_orders_count_per_country)


report_flat = monthly_revenue_per_country.reset_index()
report_long = report_flat[["sales_month", "AT", "CZ", "DE", "PL"]].melt(
    id_vars=["sales_month"],
    value_vars=["AT", "CZ", "DE", "PL"],
    var_name="country",
    value_name="total_revenue_grosze",
).sort_values(["sales_month", "country"], ignore_index=True).to_csv(sep=";", index=False)
print(report_long)

#C

raw_orders = pd.DataFrame([
    {"order_id": 1, "status": " PAID ", "amount_grosze": "12050", "country": " pl "},
    {"order_id": 2, "status": "pending", "amount_grosze": "8000", "country": "DE"},
    {"order_id": 3, "status": "paid", "amount_grosze": "0", "country": None},
    {"order_id": 4, "status": "paid", "amount_grosze": None, "country": "PL"},
    {"order_id": 5, "status": "Paid", "amount_grosze": "25000", "country": " de "},
    {"order_id": 6, "status": "cancelled", "amount_grosze": "5000", "country": "PL"},
    {"order_id": 7, "status": "refunded", "amount_grosze": "9000", "country": "PL"},
    {"order_id": 8, "status": "paid", "amount_grosze": "   ", "country": ""},
    {"order_id": 9, "status": "paid", "amount_grosze": "-10", "country": "CZ"},
])


raw_orders_copy = raw_orders.copy()

status = raw_orders_copy["status"].str.strip().str.lower()
valid_status = status.isin({"paid", "pending", "cancelled"})

country = raw_orders_copy["country"].str.strip().str.upper()
country = country.mask(country.isna() | (country == ""), "UNKNOWN")

amount = raw_orders_copy["amount_grosze"].str.strip()
amount_missing = raw_orders_copy["amount_grosze"].isna() | (amount == "")
valid_amount = amount.str.fullmatch(r"[0-9]+", na=False)

reason = pd.Series(
    np.select(
        [~valid_status, amount_missing, ~valid_amount],
        ["invalid_status", "missing_amount", "invalid_amount"],
        default="",
    ),
    index=raw_orders_copy.index
)

rejected_mask = reason != ""
rejected_orders = raw_orders_copy[rejected_mask].assign(reason=reason[rejected_mask]).sort_values("order_id")
clean_orders = pd.DataFrame({
    "order_id": raw_orders_copy["order_id"],
    "status": status,
    "country": country,
    "amount_grosze": amount,
})[~rejected_mask].sort_values("order_id")

clean_orders["amount_grosze"] = clean_orders["amount_grosze"].astype(int)

paid_orders = clean_orders.loc[clean_orders["status"] == "paid"]
country_report = paid_orders.groupby("country").agg(
    paid_orders_count=("order_id", "size"),
    paid_revenue_grosze=("amount_grosze", "sum"),
).sort_values(["paid_revenue_grosze", "country"], ascending=[False, True])
print(country_report)


customers = pd.DataFrame([
    {"customer_id": 1, "country": "PL", "channel": "ads"},
    {"customer_id": 2, "country": "DE", "channel": "ads"},
    {"customer_id": 3, "country": "PL", "channel": None},
    {"customer_id": 4, "country": "DE", "channel": "organic"},
    {"customer_id": 5, "country": "FR", "channel": "ads"},
    {"customer_id": 6, "country": "PL", "channel": "organic"},
    {"customer_id": 7, "country": "DE", "channel": "   "},
])

orders = pd.DataFrame([
    {"order_id": 101, "customer_id": 1, "status": "paid", "amount_grosze": 10000},
    {"order_id": 102, "customer_id": 1, "status": "paid", "amount_grosze": 5000},
    {"order_id": 103, "customer_id": 2, "status": "pending", "amount_grosze": 7000},
    {"order_id": 104, "customer_id": 3, "status": "paid", "amount_grosze": 2000},
    {"order_id": 105, "customer_id": 3, "status": "paid", "amount_grosze": 0},
    {"order_id": 106, "customer_id": 4, "status": "paid", "amount_grosze": 30000},
    {"order_id": 107, "customer_id": 5, "status": "paid", "amount_grosze": 50000},
    {"order_id": 108, "customer_id": 7, "status": "paid", "amount_grosze": 4000},
    {"order_id": 109, "customer_id": 4, "status": "cancelled", "amount_grosze": 12000},
])

paid_orders = orders.loc[orders["status"] == "paid"]
customers["channel"] = customers["channel"].str.strip()
customers["channel"] = customers["channel"].mask(
    customers["channel"].isna() | (customers["channel"] == ""), "unknown")
customers = customers.loc[customers["country"].isin({"PL", "DE"})]
merged_orders_customers = paid_orders.merge(customers[["channel", "customer_id"]], on="customer_id", how="inner", validate="m:1")
print(merged_orders_customers)
by_channel = customers.groupby("channel").agg(
    customers_count=("customer_id", "nunique")
).reset_index()

by_channel_paid = merged_orders_customers.groupby("channel").agg(
    paying_customers_count=("customer_id", "nunique"),
    paid_orders_count=("order_id", "nunique"),
    paid_revenue_grosze=("amount_grosze", "sum"),
).reset_index()

merged_reports = by_channel.merge(by_channel_paid, on="channel", how="left", validate="1:1")
merged_reports = merged_reports.loc[merged_reports["paid_orders_count"] >= 2].sort_values(
    ["paid_revenue_grosze", "channel"], ascending=[False, True])
print(merged_reports)


expected = pd.DataFrame([
    {"order_id": 1, "expected_grosze": 10000},
    {"order_id": 2, "expected_grosze": 20000},
    {"order_id": 3, "expected_grosze": 0},
    {"order_id": 4, "expected_grosze": 5000},
])

payments = pd.DataFrame([
    {"order_id": 1, "paid_grosze": 10000},
    {"order_id": 2, "paid_grosze": 18000},
    {"order_id": 3, "paid_grosze": 0},
    {"order_id": 5, "paid_grosze": 7000},
])

reconciliation = expected.merge(payments, on="order_id", how="outer", validate="1:1", indicator=True)

both = reconciliation["_merge"] == "both"
same_amount = reconciliation["expected_grosze"] == reconciliation["paid_grosze"]
expected_only = reconciliation["_merge"] == "left_only"
payment_only = reconciliation["_merge"] == "right_only"

reconciliation["difference_grosze"] = reconciliation["expected_grosze"] - reconciliation["paid_grosze"]

reconciliation["result"] = np.select(
    [both & same_amount, both & ~same_amount, expected_only, payment_only],
    ["matched", "amount_mismatch", "missing_payment", "unexpected_payment"],
    default=""
)
reconciliation = reconciliation.astype({
    "expected_grosze": "Int64",
    "paid_grosze": "Int64",
    "difference_grosze": "Int64",
})
reconciliation = reconciliation.sort_values("order_id")
print(reconciliation)

discrepancies = reconciliation.loc[reconciliation["result"] != "matched"].sort_values("order_id")
print(discrepancies)

summary = reconciliation[["result"]]
print(summary)
summary["rows_count"] = summary["result"].count()
summary = summary.sort_values("result")
print(summary)


orders = pd.DataFrame([
    {"order_id": 1, "status": "paid"},
    {"order_id": 2, "status": "paid"},
    {"order_id": 3, "status": "paid"},
    {"order_id": 4, "status": "pending"},
])

items = pd.DataFrame([
    {"order_id": 1, "product_id": "A", "quantity": 2, "unit_price_grosze": 1000},
    {"order_id": 1, "product_id": "A", "quantity": 1, "unit_price_grosze": 1000},
    {"order_id": 1, "product_id": "B", "quantity": 1, "unit_price_grosze": 5000},
    {"order_id": 2, "product_id": "A", "quantity": 2, "unit_price_grosze": 1000},
    {"order_id": 2, "product_id": "D", "quantity": 1, "unit_price_grosze": 2000},
    {"order_id": 3, "product_id": "C", "quantity": 1, "unit_price_grosze": 0},
    {"order_id": 4, "product_id": "B", "quantity": 3, "unit_price_grosze": 5000},
])

products = pd.DataFrame([
    {"product_id": "A", "product_name": "Keyboard", "category": "accessories"},
    {"product_id": "B", "product_name": "Monitor", "category": "screens"},
    {"product_id": "C", "product_name": "Gift", "category": "bonuses"},
    {"product_id": "D", "product_name": "Mouse", "category": "accessories"},
    {"product_id": "E", "product_name": "Cable", "category": "accessories"},
])

paid_orders = orders.loc[orders["status"] == "paid"]

orders_items_products = paid_orders.merge(items, on="order_id", how="left", validate="1:m").merge(
    products, on="product_id", how="right", validate="m:1"
)
orders_items_products["total_amount"] = orders_items_products["quantity"] * orders_items_products["unit_price_grosze"]

product_report = orders_items_products.groupby(["product_id", "product_name", "category"]).agg(
    units_sold=("quantity", "sum"),
    orders_count=("order_id", "nunique"),
    revenue_grosze=("total_amount", "sum"),
).sort_values(["revenue_grosze", "product_id"], ascending=[False, True]).reset_index()

print(product_report)

category_report = orders_items_products.groupby("category").agg(
    units_sold=("quantity", "sum"),
    orders_count=("order_id", "nunique"),
    revenue_grosze=("total_amount", "sum"),
).sort_values(["revenue_grosze", "category"], ascending=[False, True]).reset_index()
print(category_report)

assert sum(product_report["revenue_grosze"]) == orders_items_products["total_amount"].sum()
assert sum(category_report["revenue_grosze"]) == orders_items_products["total_amount"].sum()


sales = pd.DataFrame([
    {"order_id": 1, "sales_month": "2026-01", "country": "PL", "status": "paid", "amount_grosze": 12000},
    {"order_id": 2, "sales_month": "2026-01", "country": "PL", "status": "paid", "amount_grosze": 18000},
    {"order_id": 3, "sales_month": "2026-01", "country": "DE", "status": "paid", "amount_grosze": 8000},
    {"order_id": 4, "sales_month": "2026-02", "country": "PL", "status": "paid", "amount_grosze": 20000},
    {"order_id": 5, "sales_month": "2026-02", "country": "DE", "status": "pending", "amount_grosze": 15000},
    {"order_id": 6, "sales_month": "2026-02", "country": "CZ", "status": "paid", "amount_grosze": 0},
])

revenue_matrix = sales.pivot_table(
    index="sales_month",
    columns="country",
    values="amount_grosze",
    aggfunc="sum",
    fill_value=0,
)
revenue_matrix["total_revenue_grosze"] = revenue_matrix.sum(axis=1)
print(revenue_matrix)

paid_sales = sales.loc[sales["status"] == "paid"]
orders_matrix = paid_sales.pivot_table(
index="sales_month",
    columns="country",
    values="order_id",
    aggfunc="nunique",
    fill_value=0,
)
print(orders_matrix)

revenue_matrix_flat = revenue_matrix.reset_index()

long_report = revenue_matrix_flat[["sales_month", "CZ", "DE", "PL"]].melt(
    id_vars=["sales_month"],
    var_name="country",
    value_name="revenue_grosze"
).sort_values(["sales_month", "country"])
print(long_report)

assert sum(long_report["revenue_grosze"]) == revenue_matrix["total_revenue_grosze"].sum()


stock = pd.DataFrame([
    {"warehouse": "W1", "sku": "A", "on_hand": 10, "minimum_stock": 4},
    {"warehouse": "W1", "sku": "B", "on_hand": 2, "minimum_stock": 2},
    {"warehouse": "W2", "sku": "A", "on_hand": 5, "minimum_stock": 3},
    {"warehouse": "W2", "sku": "C", "on_hand": 4, "minimum_stock": 2},
])

reservations = pd.DataFrame([
    {"reservation_id": 1, "warehouse": "W1", "sku": "A", "status": "reserved", "quantity": 3},
    {"reservation_id": 2, "warehouse": "W1", "sku": "A", "status": "reserved", "quantity": 4},
    {"reservation_id": 3, "warehouse": "W1", "sku": "B", "status": "reserved", "quantity": 3},
    {"reservation_id": 4, "warehouse": "W2", "sku": "A", "status": "reserved", "quantity": 5},
    {"reservation_id": 5, "warehouse": "W2", "sku": "C", "status": "cancelled", "quantity": 2},
    {"reservation_id": 6, "warehouse": "W9", "sku": "Z", "status": "reserved", "quantity": 2},
])

selected_reservations = reservations.loc[reservations["status"] == "reserved"]

merged_stock_reservations = stock.merge(
    selected_reservations,
    on=("warehouse", "sku"),
    how="left",
    validate="1:m",
)
print(merged_stock_reservations)

stock_report = merged_stock_reservations.groupby(["warehouse", "sku", "on_hand", "minimum_stock"]).agg(
    reserved_quantity=("quantity", "sum"),
).sort_values(["warehouse", "sku"]).reset_index()

stock_report["available_quantity"] = stock_report["on_hand"] - stock_report["reserved_quantity"]
stock_report["replenishment_quantity"] = (stock_report["minimum_stock"] - stock_report["available_quantity"]).clip(lower=0)
print(stock_report)


orphan_reservations = stock.merge(
    reservations,
    on=("warehouse", "sku"),
    how="right_anti",
    validate="1:m"
).sort_values("reservation_id")
print(orphan_reservations)


first_batch = pd.DataFrame([
    {"raw_row_id": 1, "order_id": 1, "version": 1, "status": "paid", "amount_grosze": 10000},
    {"raw_row_id": 2, "order_id": 2, "version": 2, "status": "pending", "amount_grosze": 8000},
    {"raw_row_id": 3, "order_id": 3, "version": 1, "status": "paid", "amount_grosze": 0},
])

second_batch = pd.DataFrame([
    {"raw_row_id": 4, "order_id": 1, "version": 2, "status": "paid", "amount_grosze": 12000},
    {"raw_row_id": 5, "order_id": 2, "version": 2, "status": "paid", "amount_grosze": 9000},
    {"raw_row_id": 6, "order_id": 4, "version": 1, "status": "paid", "amount_grosze": 5000},
])


batches = pd.concat([
    first_batch.assign(source_batch=1),
    second_batch.assign(source_batch=2)],
    ignore_index=True
)

batches_norm = batches.assign(max_version=batches.groupby("order_id")["version"].transform("max"))
batches_norm = batches_norm.assign(is_latest=batches_norm["version"] == batches_norm["max_version"])
latest_count = batches_norm.groupby("order_id")["is_latest"].transform("sum")
mask_latest_count = latest_count > 1

rejected_orders = batches[mask_latest_count].assign(result="ambiguous_latest_version").sort_values("raw_row_id")
superseded_orders = batches[~mask_latest_count & ~batches_norm["is_latest"]].sort_values("raw_row_id")
current_orders = batches[~mask_latest_count & batches_norm["is_latest"]].sort_values("order_id")
print(rejected_orders)
print(superseded_orders)
print(current_orders)

ids = pd.concat([
    current_orders["raw_row_id"],
    rejected_orders["raw_row_id"],
    superseded_orders["raw_row_id"],]
)

assert ids.is_unique

paid_current = current_orders.loc[current_orders["status"] == "paid"]

summary = {
    "current_orders_count": len(current_orders),
    "rejected_records_count": len(rejected_orders),
    "superseded_records_count": len(superseded_orders),
    "current_paid_revenue_grosze": int(paid_current["amount_grosze"].sum()),
}
print(summary)


sales = pd.DataFrame([
    {"order_id": 1, "country": "PL", "product_id": "A", "status": "paid", "quantity": 1, "unit_price_grosze": 10000},
    {"order_id": 2, "country": "PL", "product_id": "B", "status": "paid", "quantity": 2, "unit_price_grosze": 10000},
    {"order_id": 3, "country": "PL", "product_id": "C", "status": "paid", "quantity": 2, "unit_price_grosze": 20000},
    {"order_id": 3, "country": "PL", "product_id": "C", "status": "paid", "quantity": 1, "unit_price_grosze": 20000},
    {"order_id": 4, "country": "DE", "product_id": "A", "status": "paid", "quantity": 4, "unit_price_grosze": 5000},
    {"order_id": 5, "country": "DE", "product_id": "B", "status": "paid", "quantity": 1, "unit_price_grosze": 30000},
    {"order_id": 6, "country": "DE", "product_id": "C", "status": "paid", "quantity": 3, "unit_price_grosze": 10000},
    {"order_id": 7, "country": "PL", "product_id": "D", "status": "pending", "quantity": 100, "unit_price_grosze": 10000},
])

paid_sales = sales.loc[sales["status"] == "paid"]
paid_sales["revenue_grosze"] = paid_sales["quantity"] * paid_sales["unit_price_grosze"]

grouped_sales = paid_sales.groupby(["country", "product_id"]).agg(
    units_sold=("quantity", "sum"),
    orders_count=("order_id", "nunique"),
    revenue_grosze=("revenue_grosze", "sum"),
)

grouped_sales["country_average_product_revenue_grosze"] = grouped_sales.groupby("country")["revenue_grosze"].transform("mean")

grouped_sales = grouped_sales.loc[
    (grouped_sales["units_sold"] >= 3) &
    (grouped_sales["revenue_grosze"] > grouped_sales["country_average_product_revenue_grosze"])
].sort_values(["country", "revenue_grosze", "product_id"], ascending=[True, False, True])
print(grouped_sales)


orders = pd.DataFrame([
    {"order_id": 1, "country": "PL", "status": "paid", "amount_grosze": 10000},
    {"order_id": 2, "country": "DE", "status": "paid", "amount_grosze": 20000},
    {"order_id": 3, "country": "PL", "status": "paid", "amount_grosze": 0},
    {"order_id": 4, "country": "PL", "status": "pending", "amount_grosze": 5000},
    {"order_id": 5, "country": "DE", "status": "paid", "amount_grosze": 7000},
])

refunds = pd.DataFrame([
    {"refund_id": 11, "order_id": 1, "refund_grosze": 2000},
    {"refund_id": 12, "order_id": 1, "refund_grosze": 1000},
    {"refund_id": 13, "order_id": 2, "refund_grosze": 25000},
    {"refund_id": 14, "order_id": 3, "refund_grosze": 0},
    {"refund_id": 15, "order_id": 4, "refund_grosze": 1000},
    {"refund_id": 16, "order_id": 99, "refund_grosze": 500},
])

order_status = orders[["order_id", "status"]]

merged = refunds.merge(
    order_status,
    on="order_id",
    how="left",
    validate="m:1",
    indicator=True,
)

missing_order = merged["_merge"] == "left_only"
not_paid = merged["status"] != "paid"
existing_order = merged["_merge"] == "both"

reason = pd.Series(
    np.select(
        [missing_order, existing_order & not_paid],
        ["unknown_order", "order_not_paid"],
        default=""
    ),
    index=merged.index
)

is_rejected = reason != ""
refund_cols = list(refunds.columns)

rejected_refunds = merged.loc[is_rejected, refund_cols].assign(reason=reason[is_rejected]).sort_values("order_id")
valid_refunds = merged.loc[~is_rejected, refund_cols]
print(rejected_refunds)
print(valid_refunds)

refund_totals = valid_refunds.groupby("order_id").agg(
    refund_grosze=("refund_grosze", "sum"),
).reset_index()
print(refund_totals)

paid_orders = orders.loc[orders["status"] == "paid"]

merged_orders_refunds = paid_orders.merge(refund_totals, on="order_id", how="left", validate="1:1")
merged_orders_refunds["refund_grosze"] = merged_orders_refunds["refund_grosze"].fillna(0).astype(int)
print(merged_orders_refunds)

refund_exceeds = merged_orders_refunds["refund_grosze"] > merged_orders_refunds["amount_grosze"]

rejected_orders = merged_orders_refunds.loc[
    refund_exceeds, ["order_id", "amount_grosze", "refund_grosze"]
].assign(reason="refund_exceeds_amount").sort_values("order_id")

valid_orders = merged_orders_refunds[~refund_exceeds]
print(rejected_orders)
print(valid_orders)

net_orders = valid_orders.rename(columns={"amount_grosze": "gross_grosze"}).sort_values("order_id")
net_orders["net_grosze"] = net_orders["gross_grosze"] - net_orders["refund_grosze"]
print(net_orders)

country_report = net_orders.groupby("country").agg(
    orders_count=("order_id", "nunique"),
    gross_grosze=("gross_grosze", "sum"),
    refund_grosze=("refund_grosze", "sum"),
    net_grosze=("net_grosze", "sum")
).sort_values(["net_grosze", "country"], ascending=[False, True]).reset_index()
print(country_report)


sales = pd.DataFrame([
    {"order_id": 1, "sales_month": "2026-01", "shop": "S1", "status": "paid", "amount_grosze": 10000},
    {"order_id": 2, "sales_month": "2026-01", "shop": "S1", "status": "paid", "amount_grosze": 5000},
    {"order_id": 3, "sales_month": "2026-01", "shop": "S2", "status": "paid", "amount_grosze": 0},
    {"order_id": 4, "sales_month": "2026-01", "shop": "S3", "status": "paid", "amount_grosze": 5000},
    {"order_id": 5, "sales_month": "2026-02", "shop": "S1", "status": "paid", "amount_grosze": 20000},
    {"order_id": 6, "sales_month": "2026-02", "shop": "S2", "status": "pending", "amount_grosze": 6000},
])

targets = pd.DataFrame([
    {"sales_month": "2026-01", "shop": "S1", "target_grosze": 12000},
    {"sales_month": "2026-01", "shop": "S2", "target_grosze": 0},
    {"sales_month": "2026-01", "shop": "S4", "target_grosze": 7000},
    {"sales_month": "2026-02", "shop": "S1", "target_grosze": 25000},
    {"sales_month": "2026-02", "shop": "S2", "target_grosze": 10000},
])

paid_sales = sales.loc[sales["status"] == "paid"]
paid_sales_grouped = paid_sales.groupby(["sales_month", "shop"]).agg(
    revenue_grosze=("amount_grosze", "sum"),
    paid_orders_count=("order_id", "nunique"),
).reset_index()
print(paid_sales_grouped)

sales_targets = paid_sales_grouped.merge(targets, on=("sales_month", "shop"), how="outer", validate="1:1", indicator=True)
print(sales_targets)

has_target = sales_targets["target_grosze"].notna()
difference = (sales_targets["revenue_grosze"] - sales_targets["target_grosze"]).where(has_target)
positive_target = (sales_targets["target_grosze"] > 0).fillna(False)
achievement_pct = (sales_targets["revenue_grosze"] / sales_targets["target_grosze"] * 100).where(positive_target)

above = (sales_targets["revenue_grosze"] > sales_targets["target_grosze"]).fillna(False)
on = (sales_targets["revenue_grosze"] == sales_targets["target_grosze"]).fillna(False)
below = (sales_targets["revenue_grosze"] < sales_targets["target_grosze"]).fillna(False)

result = np.select(
    [~has_target, above, on, below],
    ["no_target", "above_target", "on_target", "below_target"],
    default=""

)

sales_targets = sales_targets.assign(
    difference_grosze=difference,
    achievement_pct=achievement_pct,
    result=result,
).drop(columns="_merge").sort_values(["sales_month", "shop"])
sales_targets = sales_targets.astype({
    "revenue_grosze": "Int64",
    "paid_orders_count": "Int64",
    "target_grosze": "Int64",
    "difference_grosze": "Int64",
})
print(sales_targets)

assert sales_targets["revenue_grosze"].sum() == paid_sales["amount_grosze"].sum()
assert not sales_targets.duplicated(subset=["sales_month", "shop"]).any()
