# 353-Project

To use a specific playlist to see what songs you will like

1. Save the playlist to your Spotify Library
2. Open up SortYourMusic and log in to you account
3. Load the playlist (with all song data)
4. CTRL + Sift + I
5. Go to console and pase the following code and enter:

    function downloadFilteredCSV() {
    const rows = Array.from(document.querySelectorAll("table tr"));
    const headerIndex = rows.findIndex(row =>
        row.innerText.includes("Title") && row.innerText.includes("BPM")
    );

    if (headerIndex === -1) {
        alert("Couldn't find song data table.");
        return;
    }

    const songRows = rows.slice(headerIndex);
    const csvData = songRows.map(row =>
        Array.from(row.querySelectorAll("th, td")).map(cell =>
        `"${cell.innerText.replace(/"/g, '""')}"`
        ).join(",")
    ).join("\n");

    const blob = new Blob([csvData], { type: "text/csv" });
    const url = URL.createObjectURL(blob);
    const a = document.createElement("a");
    a.href = url;
    a.download = "playlist_songs_only.csv";
    document.body.appendChild(a);
    a.click();
    document.body.removeChild(a);
    }
    downloadFilteredCSV();