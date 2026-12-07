
import pandas as pd

# ==========================================
# 1. LOAD DATASET
# ==========================================

df = pd.read_csv("supplier_performance_data.csv")

df.columns = (
    df.columns
    .str.strip()
    .str.replace("\ufeff", "", regex=False)
)

print("Dataset Loaded Successfully")
print("Total Records:", len(df))


# ==========================================
# 2. HELPER FUNCTIONS
# ==========================================

def unique_values(series):
    values = series.dropna().astype(str).str.strip()
    return sorted(set(v for v in values if v))


def get_unique(g, col):
    values = unique_values(g[col])
    return ", ".join(values) if values else "N/A"


def get_sum(g, col):
    values = pd.to_numeric(g[col], errors="coerce")
    return round(values.sum(), 2)


def get_avg(g, col):
    values = pd.to_numeric(g[col], errors="coerce")
    return round(values.mean(), 2) if values.notna().any() else "N/A"


def get_count(g, col):
    return g[col].nunique()


# ==========================================
# 3. NUMERIC CONVERSION
# ==========================================

numeric_columns = [
    "Line Item Quantity",
    "Line Item Value",
    "Pack Price",
    "Unit Price",
    "Weight (Kilograms)",
    "Freight Cost (USD)",
    "Line Item Insurance (USD)"
]

for col in numeric_columns:
    df[col] = pd.to_numeric(df[col], errors="coerce")


# ==========================================
# 4. DATE PROCESSING
# ==========================================

date_columns = [
    "PQ First Sent to Client Date",
    "PO Sent to Vendor Date",
    "Scheduled Delivery Date",
    "Delivered to Client Date",
    "Delivery Recorded Date"
]

for col in date_columns:
    df[col] = pd.to_datetime(df[col], errors="coerce")


# ==========================================
# 5. GENERATE SUPPLIER PROFILES
# ==========================================

supplier_docs = []

for supplier_name, g in df.groupby("Vendor", dropna=True):

    # Calculate delivery delays
    delivery_delay = (
        g["Delivered to Client Date"] -
        g["Scheduled Delivery Date"]
    ).dt.days

    valid_delays = delivery_delay.dropna()

    avg_delay = (
        round(valid_delays.mean(), 2)
        if not valid_delays.empty
        else "N/A"
    )

    on_time = (
        (valid_delays <= 0).sum()
        if not valid_delays.empty
        else 0
    )

    delayed = (
        (valid_delays > 0).sum()
        if not valid_delays.empty
        else 0
    )

    delivery_records = len(valid_delays)

    on_time_rate = (
        round(on_time / delivery_records * 100, 2)
        if delivery_records > 0
        else "N/A"
    )

    doc = f"""
SUPPLIER PROFILE
================================

Supplier Name: {supplier_name}

BASIC INFORMATION
--------------------------------
Countries: {get_unique(g, 'Country')}
Managed By: {get_unique(g, 'Managed By')}
Fulfillment Method: {get_unique(g, 'Fulfill Via')}
Vendor Incoterms: {get_unique(g, 'Vendor INCO Term')}
Manufacturing Sites: {get_unique(g, 'Manufacturing Site')}

PRODUCT INFORMATION
--------------------------------
Product Groups: {get_unique(g, 'Product Group')}
Product Subclassifications: {get_unique(g, 'Sub Classification')}
Products: {get_unique(g, 'Item Description')}
Brands: {get_unique(g, 'Brand')}
Molecule/Test Types: {get_unique(g, 'Molecule/Test Type')}
Dosages: {get_unique(g, 'Dosage')}
Dosage Forms: {get_unique(g, 'Dosage Form')}

PRODUCT AND ORDER PERFORMANCE
--------------------------------
Total Orders: {g['PO / SO #'].nunique()}
Total Products: {get_count(g, 'Item Description')}
Total Quantity Ordered: {get_sum(g, 'Line Item Quantity')}
Total Order Value (USD): {get_sum(g, 'Line Item Value')}
Average Pack Price: {get_avg(g, 'Pack Price')}
Average Unit Price: {get_avg(g, 'Unit Price')}

SHIPPING INFORMATION
--------------------------------
Shipment Modes: {get_unique(g, 'Shipment Mode')}
Total Freight Cost (USD): {get_sum(g, 'Freight Cost (USD)')}
Average Freight Cost (USD): {get_avg(g, 'Freight Cost (USD)')}
Total Insurance Cost (USD): {get_sum(g, 'Line Item Insurance (USD)')}
Average Weight (KG): {get_avg(g, 'Weight (Kilograms)')}

DELIVERY PERFORMANCE
--------------------------------
Average Delivery Delay (Days): {avg_delay}
On-Time Deliveries: {on_time}
Delayed Deliveries: {delayed}
On-Time Delivery Rate (%): {on_time_rate}
Delivery Records Analyzed: {delivery_records}

DATE INFORMATION
--------------------------------
First Purchase Order Date: {g['PO Sent to Vendor Date'].min()}
Latest Purchase Order Date: {g['PO Sent to Vendor Date'].max()}
First Delivery Date: {g['Delivered to Client Date'].min()}
Latest Delivery Date: {g['Delivered to Client Date'].max()}

SUPPLIER SUMMARY
--------------------------------
Total Records: {len(g)}
Unique Purchase Orders: {g['PO / SO #'].nunique()}
Unique Shipment Numbers: {g['ASN/DN #'].nunique()}
"""

    supplier_docs.append(doc)


# ==========================================
# 6. SAVE OUTPUT
# ==========================================

if not supplier_docs:
    raise ValueError("No supplier records found.")

with open("supplier_profiles.txt", "w", encoding="utf-8") as f:
    f.write(
        "\n\n========================================\n\n".join(
            supplier_docs
        )
    )

print("\n================================")
print("SUPPLIER PROFILES GENERATED")
print("================================")
print("Total Suppliers:", len(supplier_docs))
print("Output File: supplier_profiles.txt")
print("================================")
