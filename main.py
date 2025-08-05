# -*- coding: utf-8 -*-
"""
Created on Mon Aug  4 13:06:31 2025

@author: Shiny
"""
from cleaning import clean
from fitting import fit
import sys
import pandas as pd

def main():
    history = sys.argv[1]
    playlist = sys.argv[2]
    inputPlaylist = sys.argv[3]
    
    clean(playlist, history)
    fit(inputPlaylist)
    
    outputData = pd.read_csv('bestMatches.csv')
    print(outputData)

main()