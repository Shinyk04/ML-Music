from sklearn.cluster import KMeans
from sklearn.cluster import AgglomerativeClustering
from sklearn.cluster import AffinityPropagation
from sklearn.cluster import DBSCAN
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.decomposition import PCA
#import seaborn as sns
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.pipeline import make_pipeline
from sklearn.svm import SVC
from sklearn.metrics import classification_report
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression

def fit(inputPlaylist):
    
    history = pd.read_csv('liked.csv')
    nonHist = pd.read_csv('disliked.csv')
    playlist = pd.read_csv('playlist.csv')
    allData = pd.read_csv('allData.csv')
    likedArtists = pd.read_csv('favArtists.csv')
    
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
    print(history.shape[0])
    print(minNum)
    # Combine liked and disliked data
    X = pd.concat([nonHist.head(minNum), history.head(minNum)])
    
    # Drop unnecessary columns in training data
    dropCols = ['Title', 'Artist', 'Length']
    X = X.drop(columns=dropCols)
    #X = temp.dropna()
    
    # Split data and train model
    features = ['BPM', 'Energy', 'Dance', 'Loud', 'Valence', 'Acoustic', 'Pop.']
    X_val = X[features]
    y_val = X['ID']
    
    X_train, X_test, y_train, y_test = train_test_split(X_val, y_val, test_size=0.2, random_state=42)
    model = make_pipeline(
        PCA(2),
        #SVC(kernel='linear', C=2.0, class_weight='balanced')
        #RandomForestClassifier(class_weight='balanced', random_state=42)
        LogisticRegression(class_weight='balanced')
    )
    
    model.fit(X_train, y_train)
    print(model.score(X_test, y_test))
    print(classification_report(y_test, model.predict(X_test)))
    
    
    # Add a column with the prediction and make a new datafram with only songs with 
    # a positive prediction (concat with favourite artists' songs)
    testData['prediction'] = model.predict(inputData)
    bestMatches = pd.concat([testData[testData['prediction'] == 1], person]).drop_duplicates()
    
    bestMatches.to_csv('bestMatches.csv', index=False)
    y_predicted = model.predict(X_test)

# Transform the full dataset (both liked and disliked) using the trained pipeline
# X_pca = model.named_steps['pca'].transform(X_val)

# # Plot
# plt.figure(figsize=(10, 6))
# plt.scatter(
#     X_pca[y_val == 1, 0],  # x-axis: 1st PCA component for liked
#     X_pca[y_val == 1, 1],  # y-axis: 2nd PCA component for liked
#     color='blue', label='Liked', alpha=0.7
# )
# plt.scatter(
#     X_pca[y_val == 0, 0],  # x-axis: 1st PCA component for disliked
#     X_pca[y_val == 0, 1],  # y-axis: 2nd PCA component for disliked
#     color='red', label='Disliked', alpha=0.7
# )

# plt.title('PCA Projection of Songs')
# plt.xlabel('Principal Component 1')
# plt.ylabel('Principal Component 2')
# plt.legend()
# plt.grid(True)
# plt.show()
# =============================================================================
# #model = AffinityPropagation(random_state=None)
# #model = DBSCAN(eps=1.1, min_samples=4)
# #model = KMeans(n_clusters=15)
# model = AgglomerativeClustering(n_clusters=3)
# y = model.fit_predict(X)
# # Visualize the clusters (example plot)
# plt.scatter(X['Counts'], X['Energy'], c=y, alpha=0.5)
# plt.xlabel('PCA Component 1')
# plt.ylabel('PCA Component 2')
# plt.title('KMeans Clustering with PCA Projection')
# plt.colorbar(label='Cluster')
# plt.grid(True)
# plt.show()
# =============================================================================

# =============================================================================
# # Compute correlation matrix
# corr = X.corr(numeric_only=True)
# 
# # Plot heatmap
# plt.figure(figsize=(10, 8))
# sns.heatmap(corr, annot=True, cmap='coolwarm', fmt=".2f")
# plt.title('Feature Correlation')
# #plt.show()
# 
# sns.pairplot(X, y_vars=['Counts'], x_vars=['BPM', 'Energy', 'Dance', 'Loud', 'Valence', 'Acoustic', 'Pop.'], kind='reg')
# plt.suptitle('Feature Relationships with Counts', y=1.02)
# plt.show()
# =============================================================================

# # Select features and target
# features = ['BPM', 'Energy', 'Dance', 'Loud', 'Valence', 'Acoustic', 'Pop.']
# X_val = X[features]
# y_val = X['ID']

# # Split and train
# X_train, X_test, y_train, y_test = train_test_split(X_val, y_val, test_size=0.2, random_state=42)
# model = LinearRegression()
# model.fit(X_train, y_train)

# # View coefficients
# for f, coef in zip(features, model.coef_):
#     print(f"{f}: {coef:.2f}")

# rf = RandomForestRegressor(n_estimators=100, random_state=42)
# rf.fit(X_train, y_train)

# # Plot feature importances
# importances = pd.Series(rf.feature_importances_, index=features).sort_values()
# importances.plot(kind='barh', title='Feature Importance for Counts')
# plt.xlabel('Importance')
# plt.show()