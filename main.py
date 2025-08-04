# -*- coding: utf-8 -*-
"""
Created on Mon Aug  4 13:06:31 2025

@author: Shiny
"""
from cleaning import clean
from plotting import fit
import sys

def main():
    history = sys.argv[1]
    playlist = sys.argv[2]
    inputPlaylist = sys.argv[3]
    
    clean(playlist, history)
    fit(inputPlaylist)
    
    print(playlist)

main()