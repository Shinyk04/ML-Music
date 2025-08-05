# 353-Project

**Running the Program:**

In order to run the program you must have csv files of:
1. Your listening history via Last.fm (there are many tools online to extract this data):
    https://mainstream.ghan.nl/export.html#:~:text=Last.fm%20data%20export&text=Enter%20Last.fm%20username%2C%20select,a%20minute%20or%20two%20generally.
2. A training playlist (ideally with most of your recently listened to songs weather you liked them or not)**
3. A playlist which you want filtered**

    With all the files in the same directory as the main.py file run this file with command line arguments of your listening history, the training playlist, and the playlist of interest, eg.
        python3 main.py listening_history.csv playlist_data.csv input_playlist.csv

***To use a specific playlist to see what songs you will like***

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
