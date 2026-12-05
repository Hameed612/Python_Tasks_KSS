# =====================================================================
# HOUSE PRICE CATEGORY CLASSIFIER  (9 Machine Learning Algorithms)
# Goal: Predict whether a house is 'Affordable', 'Mid Range' or 'Luxury'
#       using details such as bedrooms, size, location, grade, etc.
# =====================================================================


# ---------------------------------------------------------------------
# STEP 1: IMPORT LIBRARIES
# ---------------------------------------------------------------------
# Importing required libraries
import numpy as np                  # NumPy: used for fast numerical operations and np.select()
import pandas as pd                 # Pandas: used for reading and handling table-like data (DataFrames)


# ---------------------------------------------------------------------
# STEP 2: LOAD THE DATASET
# ---------------------------------------------------------------------
# Loading dataset
dataset = pd.read_csv("kc_house_data.csv")   # Read the CSV file into a Pandas DataFrame called 'dataset'
print(dataset.head())                        # Display the first 5 rows to quickly see what the data looks like


# ---------------------------------------------------------------------
# STEP 3: HANDLE MISSING VALUES
# ---------------------------------------------------------------------
# Fill missing values (empty cells) so the models do not fail
# bedrooms is a whole number, so we fill gaps with the mode (most common value)
dataset['bedrooms'] = dataset['bedrooms'].fillna(dataset['bedrooms'].mode()[0])
# bathrooms can be decimal (like 2.5), so we fill gaps with the mean (average)
dataset['bathrooms'] = dataset['bathrooms'].fillna(dataset['bathrooms'].mean())
# sqft_living (living area size) gaps are filled with the average size
dataset['sqft_living'] = dataset['sqft_living'].fillna(dataset['sqft_living'].mean())
# price gaps are filled with the average price
dataset['price'] = dataset['price'].fillna(dataset['price'].mean())


# ---------------------------------------------------------------------
# STEP 4: CREATE THE TARGET COLUMN (WHAT WE WANT TO PREDICT)
# ---------------------------------------------------------------------
# Price Category (target)
# np.select checks the conditions one by one and gives the matching label
dataset['Price Category'] = np.select(
    # List of conditions to check
    [dataset['price'] >= 1000000,                                         # Condition 1: price is 1 million or more
     (dataset['price'] >= 500000) & (dataset['price'] < 1000000),         # Condition 2: price between 500k and 1 million
     dataset['price'] < 500000],                                          # Condition 3: price is below 500k
    # Labels matching the conditions above (same order)
    ['Luxury', 'Mid Range', 'Affordable'],
    # If no condition matches, use this label
    default='Affordable'
)
print('\nPrice Category counts:')                  # Print a heading
print(dataset['Price Category'].value_counts())    # Show how many houses fall in each category


# ---------------------------------------------------------------------
# STEP 5: SELECT FEATURES (X) AND TARGET (y)
# ---------------------------------------------------------------------
# Selecting features (X) and target (y)
# price is NOT a feature, because the category is made from it
# (if we used price, the model would just "cheat" and the result would be meaningless)
features = ['bedrooms', 'bathrooms', 'sqft_living', 'sqft_lot', 'floors',      # House size/layout details
            'waterfront', 'view', 'condition', 'grade', 'sqft_above',           # Quality and view details
            'sqft_basement', 'yr_built', 'lat', 'long']                         # Basement, year built, location

dataset = dataset.dropna(subset=features)   # drop rows still missing values in any feature column

X = dataset[features].values                # X = input data (only the feature columns) as a NumPy array
y = dataset['Price Category'].values        # y = output labels (what we want to predict)

# Display shape of data
print('-'*80)                                                            # Print a line of 80 dashes as a separator
print(f'Shape of X is {X.shape}\nShape of y is {y.shape}')              # Shape = (number of rows, number of columns)


# ---------------------------------------------------------------------
# STEP 6: SPLIT DATA INTO TRAINING AND TESTING SETS
# ---------------------------------------------------------------------
# Splitting dataset into training and testing sets
from sklearn.model_selection import train_test_split    # Import the splitting function
X_train, X_test, y_train, y_test = train_test_split(
    X, y,                  # The data to split
    test_size=0.2,         # 20% of data is kept for testing, 80% is used for training
    random_state=0,        # Fixed seed so we get the same split every time we run
    stratify=y             # Keep the same proportion of each category in train and test
)

print('-'*80)                                                            # Separator line
print(f"Length of X_train: {len(X_train)}\nLength of X_test: {len(X_test)}")   # Number of rows in training/testing inputs
print(f"Length of y_train: {len(y_train)}\nLength of y_test: {len(y_test)}")   # Number of rows in training/testing labels


# -----------------------------
# STEP 7: FEATURE SCALING
# -----------------------------
# Different features have different ranges:
#   sqft_lot ~ 500 to 1,000,000      bedrooms ~ 1 to 10
# Large values dominate small values, so the model becomes biased.
# Standardization: Z = (X - Mean) / Standard Deviation
# After scaling: Mean = 0, Standard deviation = 1
from sklearn.preprocessing import StandardScaler    # Import the scaler tool
sc = StandardScaler()                               # Create a scaler object

# fit() learns mean and std of each column, transform() scales using them
X_train = sc.fit_transform(X_train)                 # Learn from training data AND scale it

# Transform test data (important: do NOT fit again)
# We reuse the training mean/std so the test data stays "unseen"
X_test = sc.transform(X_test)                       # Only scale the test data


# ---------------------------------------------------------------------
# STEP 8: PREPARE FOR MODEL COMPARISON
# ---------------------------------------------------------------------
from sklearn.metrics import accuracy_score          # Import accuracy: % of correct predictions
results = {}                                        # Empty dictionary to store each model's accuracy


# ============================================================
# 1. Support Vector Machine (SVM)
# ============================================================
# SVM finds the best boundary that maximizes the margin between classes.
from sklearn.svm import SVC                         # Import the SVM classifier
classifier = SVC()                                  # Create the SVM model with default settings
print(classifier)                                   # Show the model and its settings

classifier.fit(X_train, y_train)                    # Train the model using the training data
y_pred = classifier.predict(X_test)                 # Predict categories for the unseen test data

print('\n'+'-'*20+'Accuracy Score on the Test set'+'-'*20)         # Print a heading
print("{:.0%}".format(accuracy_score(y_test, y_pred)))              # Compare predictions with real answers, show as %
results['1. SVM'] = accuracy_score(y_test, y_pred)                  # Save the accuracy for the final comparison


# ============================================================
# 2. Logistic Regression
# ============================================================
# Predicts probability of each class and picks the most likely one.
from sklearn.linear_model import LogisticRegression              # Import Logistic Regression
classifier = LogisticRegression(max_iter=1000)                   # Create model; allow up to 1000 learning steps so it converges
print(classifier)                                                # Show the model and its settings

classifier.fit(X_train, y_train)                                 # Train the model
y_pred = classifier.predict(X_test)                              # Predict on test data

print('\n'+'-'*20+'Accuracy Score on the Test set'+'-'*20)      # Print a heading
print("{:.0%}".format(accuracy_score(y_test, y_pred)))           # Print accuracy as a percentage
results['2. Logistic Regression'] = accuracy_score(y_test, y_pred)   # Save accuracy


# ============================================================
# 3. Naive Bayes
# ============================================================
# Assumes features are independent and uses probability to pick the class.
from sklearn.naive_bayes import GaussianNB                       # Import Gaussian Naive Bayes (for continuous numbers)
classifier = GaussianNB()                                        # Create the model
print(classifier)                                                # Show the model

classifier.fit(X_train, y_train)                                 # Train the model
y_pred = classifier.predict(X_test)                              # Predict on test data

print('\n'+'-'*20+'Accuracy Score on the Test set'+'-'*20)      # Print a heading
print("{:.0%}".format(accuracy_score(y_test, y_pred)))           # Print accuracy as a percentage
results['3. Naive Bayes'] = accuracy_score(y_test, y_pred)       # Save accuracy


# ============================================================
# 4. Decision Tree Classifier
# ============================================================
# Splits data into branches based on feature values, like a flowchart.
from sklearn.tree import DecisionTreeClassifier                  # Import Decision Tree
classifier = DecisionTreeClassifier(random_state=0)              # Create tree; random_state gives repeatable results
print(classifier)                                                # Show the model

classifier.fit(X_train, y_train)                                 # Train the model
y_pred = classifier.predict(X_test)                              # Predict on test data

print('\n'+'-'*20+'Accuracy Score on the Test set'+'-'*20)      # Print a heading
print("{:.0%}".format(accuracy_score(y_test, y_pred)))           # Print accuracy as a percentage
results['4. Decision Tree'] = accuracy_score(y_test, y_pred)     # Save accuracy


# ============================================================
# 5. Random Forest Classifier
# ============================================================
# Builds many decision trees and combines their votes.
from sklearn.ensemble import RandomForestClassifier              # Import Random Forest
classifier = RandomForestClassifier(random_state=0)              # Create forest (default 100 trees)
print(classifier)                                                # Show the model

classifier.fit(X_train, y_train)                                 # Train all the trees
y_pred = classifier.predict(X_test)                              # Trees vote; majority vote is the prediction

print('\n'+'-'*20+'Accuracy Score on the Test set'+'-'*20)      # Print a heading
print("{:.0%}".format(accuracy_score(y_test, y_pred)))           # Print accuracy as a percentage
results['5. Random Forest'] = accuracy_score(y_test, y_pred)     # Save accuracy


# ============================================================
# 6. K-Nearest Neighbors (KNN)
# ============================================================
# Looks at the K most similar houses and takes the majority class.
from sklearn.neighbors import KNeighborsClassifier               # Import KNN
classifier = KNeighborsClassifier(n_neighbors=5)                 # Create model; look at the 5 closest houses
print(classifier)                                                # Show the model

classifier.fit(X_train, y_train)                                 # "Train" (KNN just stores the training data)
y_pred = classifier.predict(X_test)                              # For each test house, find 5 nearest and vote

print('\n'+'-'*20+'Accuracy Score on the Test set'+'-'*20)      # Print a heading
print("{:.0%}".format(accuracy_score(y_test, y_pred)))           # Print accuracy as a percentage
results['6. KNN'] = accuracy_score(y_test, y_pred)               # Save accuracy


# ============================================================
# 7. Gradient Boosting Classifier
# ============================================================
# Builds trees one after another, each fixing the mistakes of the previous.
from sklearn.ensemble import GradientBoostingClassifier          # Import Gradient Boosting
classifier = GradientBoostingClassifier(random_state=0)          # Create model with repeatable results
print(classifier)                                                # Show the model

classifier.fit(X_train, y_train)                                 # Train trees step by step
y_pred = classifier.predict(X_test)                              # Predict on test data

print('\n'+'-'*20+'Accuracy Score on the Test set'+'-'*20)      # Print a heading
print("{:.0%}".format(accuracy_score(y_test, y_pred)))           # Print accuracy as a percentage
results['7. Gradient Boosting'] = accuracy_score(y_test, y_pred) # Save accuracy


# ============================================================
# 8. AdaBoost Classifier
# ============================================================
# Builds many weak trees one after another; each new tree focuses more on
# the houses the previous trees got wrong, then all trees vote.
from sklearn.ensemble import AdaBoostClassifier                  # Import AdaBoost
classifier = AdaBoostClassifier(
    n_estimators=200,       # Use 200 weak trees
    learning_rate=0.5,      # How much each tree contributes (smaller = slower, more careful learning)
    random_state=0          # Repeatable results
)
print(classifier)                                                # Show the model

classifier.fit(X_train, y_train)                                 # Train the weak trees one by one
y_pred = classifier.predict(X_test)                              # Predict on test data

print('\n'+'-'*20+'Accuracy Score on the Test set'+'-'*20)      # Print a heading
print("{:.0%}".format(accuracy_score(y_test, y_pred)))           # Print accuracy as a percentage
results['8. AdaBoost'] = accuracy_score(y_test, y_pred)          # Save accuracy


# ============================================================
# 9. Neural Network (MLP Classifier)
# ============================================================
# Layers of connected neurons learn non-linear patterns in the features.
# Works well here because the features are already standardized.
from sklearn.neural_network import MLPClassifier                 # Import the neural network (Multi-Layer Perceptron)
classifier = MLPClassifier(
    hidden_layer_sizes=(64, 32),   # Two hidden layers: first with 64 neurons, second with 32 neurons
    max_iter=500,                  # Maximum number of training rounds
    early_stopping=True,           # Stop early if the model stops improving (avoids overfitting)
    random_state=0                 # Repeatable results
)
print(classifier)                                                # Show the model

classifier.fit(X_train, y_train)                                 # Train the neural network
y_pred = classifier.predict(X_test)                              # Predict on test data

print('\n'+'-'*20+'Accuracy Score on the Test set'+'-'*20)      # Print a heading
print("{:.0%}".format(accuracy_score(y_test, y_pred)))           # Print accuracy as a percentage
results['9. Neural Network (MLP)'] = accuracy_score(y_test, y_pred)   # Save accuracy


# ============================================================
# FINAL COMPARISON OF ALL 9 MODELS
# ============================================================
print('\n' + '='*13 + ' MODEL COMPARISON (Accuracy) ' + '='*13)   # Print the comparison heading
# Sort models by accuracy (highest first) and loop through them
for name, score in sorted(results.items(), key=lambda x: x[1], reverse=True):
    print(f"{name:<25}: {score:.2%}")                            # Print model name (left-aligned) and accuracy with 2 decimals
print("\nBest Model:", max(results, key=results.get))             # Print the name of the model with the highest accuracy