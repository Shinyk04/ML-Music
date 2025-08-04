from bs4 import BeautifulSoup
import pandas as pd

# Load your saved HTML file
with open("songs.html", "r", encoding="utf-8") as f:
    soup = BeautifulSoup(f, "html.parser")

# Find the table
table = soup.find("table", {"id": "song-table"})

# Extract rows
rows = []
for tr in table.find_all("tr"):
    cells = tr.find_all(["td", "th"])
    rows.append([cell.get_text(strip=True) for cell in cells])

# Convert to DataFrame and save
df = pd.DataFrame(rows[1:], columns=rows[0])  # First row is header
df.to_csv("songs.csv", index=False)

print("Extracted and saved as songs.csv")
