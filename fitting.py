import pandas as pd
from sklearn.decomposition import PCA
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.metrics import classification_report
from sklearn.linear_model import LogisticRegression

def fit(inputPlaylist):
    
    # Read in filtered data
    history = pd.read_csv('liked.csv')
    nonHist = pd.read_csv('disliked.csv')
    likedArtists = pd.read_csv('favArtists.csv')
    
    # Load in playlist to analyze
    test = pd.read_csv(inputPlaylist)
    
    # Drop unnecessary columns from the playlist of interest
    dropCols = ['Length', '#', 'Release', 'A.Sep', 'Rnd']
    testData = test.drop(columns=dropCols)
    testData = testData.dropna()
    
    # Assume any song by a favourite artist passes
    likedArtists['Artist'] = likedArtists['Artist'].str.lower() 
    likedArtists = likedArtists.drop('SongCount', axis=1)
    testData['Artist'] = testData['Artist'].str.lower()
    person = testData.merge(likedArtists, on='Artist', how='inner')
    person['prediction'] = 1
    
    # Final clean up of input playlist
    dropCols = ['Title', 'Artist']
    inputData = testData.drop(columns=dropCols)
    
    # Get rid of Nan columns in liked and disliked history
    nonHist = nonHist.dropna()
    history = history.dropna()
    
    # Assign 'liked' and 'disliked' ID
    nonHist['ID'] = 0
    history['ID'] = 1
    
    minNum = min(len(nonHist), len(history))
    
    # Combine liked and disliked data
    X = pd.concat([nonHist.head(minNum), history.head(minNum)])
    
    # Drop unnecessary columns in training data
    dropCols = ['Title', 'Artist', 'Length']
    X = X.drop(columns=dropCols)
    
    # Split data and train model
    features = ['BPM', 'Energy', 'Dance', 'Loud', 'Valence', 'Acoustic', 'Pop.']
    X_val = X[features]
    y_val = X['ID']
    weights = X['Counts'] / X['Counts'].mean()
    
    X_train, X_test, y_train, y_test, w_train, w_test = train_test_split(X_val, y_val, weights, test_size=0.2, random_state=42)
    model = make_pipeline(
        PCA(2),
        LogisticRegression(class_weight='balanced')
    )
    
    model.fit(X_train, y_train)
    #print(model.score(X_test, y_test))
    #print(classification_report(y_test, model.predict(X_test)))
    
    
    # Add a column with the prediction and make a new datafram with only songs with 
    # a positive prediction (concat with favourite artists' songs)
    testData['prediction'] = model.predict(inputData)
    bestMatches = pd.concat([testData[testData['prediction'] == 1], person]).drop_duplicates()
    
    bestMatches.to_csv('bestMatches.csv', index=False)