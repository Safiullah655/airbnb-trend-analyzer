
# Airbnb Booking Trend Analyzer
import pandas as pd
import matplotlib.pyplot as plt
import os

# -----------------------------
# Load the dataset
# -----------------------------

# Dataset ka path define kiya gaya hai jahan listings.csv file maujood hai
file_path = r"Q:\\programs\\4th Semester\\Big Data\\Project\\listings.csv"

# CSV file ko load karne ke liye function banaya gaya hai
def load_csv(path):
    if not os.path.exists(path):
        print("File not found:", path)  # Agar file exist nahi karti to message print hoga
        return None
    try:
        df = pd.read_csv(path)  # File ko pandas se read kiya gaya hai
        return df
    except Exception as e:
        print("Error reading CSV:", e)  # Agar koi error aaye to uska message show hoga
        return None


df = load_csv(file_path)  # Dataset load ho raha hai
if df is None:
    exit()  # Agar data load na ho to program yahin ruk jaayega

# -----------------------------
# Data Cleaning
# -----------------------------

# Price column ko clean kiya ja raha hai ($ aur , ko remove karke float me convert kiya gaya hai)
if "price" in df.columns:
    df["price"] = df["price"].replace(r"[\\$,]", "", regex=True).astype(float)

# Sirf unhi rows ko rakha gaya hai jahan required columns me missing values nahi hain
required_columns = [
    col
    for col in [
        "price",
        "availability_365",
        "reviews_per_month",
        "number_of_reviews",
        "room_type",
        "neighbourhood",
        "review_scores_rating",
    ]
    if col in df.columns  # Ensure kiya gaya hai ke column dataset me maujood ho
]

if required_columns:
    df.dropna(subset=required_columns, inplace=True)  # Missing values ko remove kiya gaya hai
else:
    print("Required columns not found in dataset.")  # Agar required columns hi nahi milay
    exit()

# -----------------------------
# Pricing Analysis
# -----------------------------

# Har neighborhood ke liye average price calculate kiya gaya hai
if "neighbourhood" in df.columns and "price" in df.columns:
    price_by_neighborhood = df.groupby("neighbourhood")["price"].mean()
else:
    price_by_neighborhood = pd.Series()  # Agar columns missing hain to empty series bana di

# Room type ke basis par bhi average price nikala gaya hai
if "room_type" in df.columns and "price" in df.columns:
    price_by_room_type = df.groupby("room_type")["price"].mean()
else:
    price_by_room_type = pd.Series()

# -----------------------------
# Booking Trend Analysis
# -----------------------------

# Neighborhood ke hisaab se average availability (saal ke kitne din available hota hai) nikala gaya hai
if "neighbourhood" in df.columns and "availability_365" in df.columns:
    availability_by_neighborhood = df.groupby("neighbourhood")[
        "availability_365"
    ].mean()
else:
    availability_by_neighborhood = pd.Series()

# Room type ke hisaab se monthly review trends calculate kiye gaye hain
if "room_type" in df.columns and "reviews_per_month" in df.columns:
    review_trends = df.groupby("room_type")["reviews_per_month"].mean()
else:
    review_trends = pd.Series()

# -----------------------------
# Data Visualization
# -----------------------------

# Bar chart plot karne ka function banaya gaya hai
def plot_bar(data, title, xlabel, ylabel):
    if not data.empty:
        data.plot(kind="bar", color="skyblue", edgecolor="black")  # Skyblue color ka bar chart
        plt.title(title)  # Chart ka title set kiya gaya hai
        plt.xlabel(xlabel)  # X-axis label
        plt.ylabel(ylabel)  # Y-axis label
        plt.grid(axis="y", linestyle="--", alpha=0.7)  # Grid lines for better readability
        plt.tight_layout()
        plt.show()  # Chart display hoga
    else:
        print(f"No data available for: {title}")  # Agar data empty ho to message show hoga

# Neeche different charts plot kiye gaye hain jo analysis ko visualize karte hain

plot_bar(
    price_by_neighborhood,
    "Average Price by Neighborhood",
    "Neighborhood",
    "Average Price ($)",
)
plot_bar(
    price_by_room_type, "Average Price by Room Type", "Room Type", "Average Price ($)"
)
plot_bar(
    availability_by_neighborhood,
    "Average Availability by Neighborhood",
    "Neighborhood",
    "Availability (Days)",
)
plot_bar(
    review_trends,
    "Average Reviews per Month by Room Type",
    "Room Type",
    "Reviews per Month",
)
