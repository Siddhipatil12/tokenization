# One Hot Encoding

from sklearn.preprocessing import OneHotEncoder
import numpy as np

# Sample Data
tokens = ["Cat", "Dog", "Mouse"]

#Usnig Scikit-learn for One-Hot Encoding
words = np.array(tokens).reshape(-1,1)
#print(words)

#Initialize the OHE
encoder = OneHotEncoder(sparse_output=False)
one_hot_matrix = encoder.fit_transform(words)
print(one_hot_matrix)

# Transform new data
new_word = np.array(["Dog"]).reshape(-1,1)
encoder_new_word = encoder.transform(new_word)
print(f"One-hot encoding for 'Dog': {encoder_new_word}")