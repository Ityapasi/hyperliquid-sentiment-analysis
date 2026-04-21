import gdown
import os

# Force working directory to project root
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
print("Working directory:", os.getcwd())

# Create data folder
os.makedirs("data", exist_ok=True)

# Download files
print("Downloading sentiment.csv...")
gdown.download(
    "https://drive.google.com/uc?id=1PgQC0tO8XN-wqkNyghWc_-mnrYv_nhSf",
    "data/sentiment.csv",
    quiet=False,

)

print("\nDownloading trades.csv...")
gdown.download(
    "https://drive.google.com/uc?id=1IAfLZwu6rJzyWKgBToqwSmmVYU6VbjVs",
    "data/trades.csv",
    quiet=False,
)

print("\n✅ Download complete!")
print("Files saved to:", os.path.abspath("data"))

# Verify
for f in ["data/sentiment.csv", "data/trades.csv"]:
    if os.path.exists(f):
        size_mb = os.path.getsize(f) / 1024 / 1024
        print(f"  ✓ {f} ({size_mb:.2f} MB)")
    else:
        print(f"  ✗ {f} MISSING!")
