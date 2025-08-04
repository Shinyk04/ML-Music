# -*- coding: utf-8 -*-
"""
Created on Sun Jul 20 16:48:50 2025

@author: Shiny
"""
import pandas as pd

def clean(playlist, history):
    playlist = pd.read_csv('playlist_data.csv')
    history = pd.read_csv('listening_history.csv', parse_dates=['utc_time'])
    
    # Get rid of irrelevant cols
    dropCols = ['Release', 'A.Sep', 'Rnd', '#']
    playlistDropped = playlist.drop(columns=dropCols)
    
    # Count how many times each track was played and add a col with this info
    groupedHistory = history.groupby(['artist', 'track']).size()
    newHistory = groupedHistory.reset_index(name='Counts')
    renamedHistory = newHistory.rename(columns={'artist': 'Artist', 'track': 'Title'})
    
    # Combine listening histery with liked songs
    allData = pd.merge(renamedHistory, playlistDropped, on=['Title', 'Artist'], how='inner')
    
    # Count how many songs from each artist was listened to multiple times
    repeatHist = renamedHistory[renamedHistory['Counts'] > 3]
    artistCount = repeatHist.groupby("Artist")["Title"].nunique().reset_index(name='SongCount')
    likedArtist = artistCount[artistCount['SongCount'] >= 10]
    
    
    # Separate listening history intosongs the user continuously listens to, and
    # songs that were tried but disliked (not listened to more than 3 times)
    nonRepeat = allData[allData['Counts'] <= 3]
    repeatHist = allData[allData['Counts'] > 3]
    
    
    likedArtist.to_csv('favArtists.csv', index=False)
    repeatHist.to_csv('liked.csv', index=False)
    nonRepeat.to_csv('disliked.csv', index=False)
    playlistDropped.to_csv('playlist.csv', index=False)
    allData.to_csv('allData.csv', index=False)
