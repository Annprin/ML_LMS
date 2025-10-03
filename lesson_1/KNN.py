import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier


data = pd.read_csv("penguins.csv")
data = data.dropna()
labels = data.species
features = data[['bill_length_mm', 'bill_depth_mm']]
train_features, test_features, train_labels, test_labels = train_test_split( 
            features, labels, test_size=0.2, random_state=123)
accuracy = []
for k in range(1, 10):
    for grid in ("uniform", "distance"):
        knn = KNeighborsClassifier(n_neighbors=k, weights=grid)
        knn.fit(train_features, train_labels)
        pred_labels = knn.predict(test_features)
        accuracy.append(sum(pred_labels == test_labels) / len(test_labels))

print('Best accuracy: {:.6f}'.format(max(accuracy))) 
print('Worst accuracy: {:.6f}'.format(min(accuracy)))