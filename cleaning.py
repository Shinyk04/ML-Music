# -*- coding: utf-8 -*-
"""
Created on Sun Jul 20 16:48:50 2025

@author: Shiny
"""
import pandas as pd

playlist = pd.read_csv('playlist_data.csv')
history = pd.read_csv('listening_history.csv', parse_dates=['utc_time'])

# Get rid of irrelevant cols
dropCols = ['Release', 'A.Sep', 'Rnd', '#']
playlistDropped = playlist.drop(columns=dropCols)

# Count how many times each track was played and add a col with this info
groupedHistory = history.groupby(['artist', 'track']).size()

newHistory = groupedHistory.reset_index(name='Counts')
renamedHistory = newHistory.rename(columns={'artist': 'Artist', 'track': 'Title'})

print(renamedHistory)

allData = pd.merge(renamedHistory, playlistDropped, on=['Title', 'Artist'], how='inner')

print(allData)

# Drop any song played less than 4 times
repeatHist = renamedHistory[renamedHistory['Counts'] > 3]

# Count how many songs from each artist was listened to multiple times
artistCount = repeatHist.groupby("Artist")["Title"].nunique().reset_index(name='SongCount')
likedArtist = artistCount[artistCount['SongCount'] >= 10]

print(likedArtist)

# Only consider songs saved to the playlist
nonRepeat = allData[allData['Counts'] <= 3]
repeatHist = allData[allData['Counts'] > 3]



likedArtist.to_csv('artist.csv', index=False)
repeatHist.to_csv('history.csv', index=False)
nonRepeat.to_csv('nonHist.csv', index=False)
playlistDropped.to_csv('playlist.csv', index=False)
allData.to_csv('allData.csv', index=False)
