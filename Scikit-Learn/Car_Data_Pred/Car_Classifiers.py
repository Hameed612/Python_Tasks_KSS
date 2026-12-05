import numpy as np                      # numpy = tool for maths on numbers/arrays (short name: np)
import pandas as pd                     # pandas = tool for working with tables like Excel (short name: pd)

dataset = pd.read_csv("cardata.csv")    # read the CSV file and store it in a table called "dataset"
print(dataset.head())                   # show the first 5 rows so we can see what the data looks like

# ---------------------------------------------------------------
# STEP 1: Create the target column (what we want to predict)
# ---------------------------------------------------------------
dataset['Price Category'] = np.select(          # np.select = pick a label depending on a condition
    [dataset['Selling_Price'] >= 8,                                 # condition 1: price is 8 lakhs or more
     (dataset['Selling_Price'] >= 3) & (dataset['Selling_Price'] < 8),  # condition 2: price is from 3 up to (not including) 8
     dataset['Selling_Price'] < 3],                                 # condition 3: price is below 3 lakhs
    ['Premium', 'Mid Range', 'Affordable'],     # label given for condition 1, 2, 3 (in the same order)
    default='Affordable'                        # if nothing matches, use "Affordable"
)                                               # new column "Price Category" is now added to the table
print('\nPrice Category counts:')               # print a heading (\n = blank line before it)
print(dataset['Price Category'].value_counts()) # count how many cars are in each category

# ---------------------------------------------------------------
# STEP 2: Convert text columns into numbers (models only understand numbers)
# ---------------------------------------------------------------
dataset = pd.get_dummies(                       # get_dummies = turn each text value into its own 0/1 column
    dataset,                                    # the table to convert
    columns=['Fuel_Type', 'Seller_Type', 'Transmission'],   # the text columns to convert
    drop_first=True,                            # remove one extra column per group (it can be worked out from the others)
    dtype=int                                   # store results as 0/1 numbers instead of True/False
)                                               # Car_Name is NOT converted because it has 98 different names

# ---------------------------------------------------------------
# STEP 3: Choose features (X = inputs) and target (y = answer)
# ---------------------------------------------------------------
features = [c for c in dataset.columns          # go through every column name in the table...
            if c not in ['Car_Name', 'Selling_Price', 'Price Category']]  # ...and keep all except these 3
                                                # Selling_Price is removed because the category was made from it (would be cheating)
print('\nFeatures used:', features)              # show which columns the models will learn from

X = dataset[features].values                    # X = table of input columns, as plain numbers
y = dataset['Price Category'].values            # y = the correct answers (Premium / Mid Range / Affordable)

print('-'*80)                                   # print a line of 80 dashes as a separator
print(f'Shape of X is {X.shape}\nShape of y is {y.shape}')  # show size: (rows, columns) of X and number of rows of y

# ---------------------------------------------------------------
# STEP 4: Split data into training set and testing set
# ---------------------------------------------------------------
from sklearn.model_selection import train_test_split   # import the function that splits data
X_train, X_test, y_train, y_test = train_test_split(   # split into 4 parts: train inputs/answers, test inputs/answers
    X, y,                                       # the data to split
    test_size=0.2,                              # 20% goes to testing, 80% to training
    random_state=0,                             # fixed number so the split is the same every run
    stratify=y                                  # keep the same % of each category in both train and test
)

print('-'*80)                                   # separator line
print(f"Length of X_train: {len(X_train)}\nLength of X_test: {len(X_test)}")  # how many rows for training and testing inputs
print(f"Length of y_train: {len(y_train)}\nLength of y_test: {len(y_test)}")  # how many answers for training and testing


# ---------------------------------------------------------------
# STEP 5: Feature Scaling (bring all columns to a similar range)
# ---------------------------------------------------------------
# Kms_Driven is huge (thousands) but Owner is tiny (0 to 3). Big numbers would dominate.
# Formula used: Z = (value - mean) / standard deviation
from sklearn.preprocessing import StandardScaler   # import the scaling tool
sc = StandardScaler()                           # create a scaler object

X_train = sc.fit_transform(X_train)             # fit = learn mean & std from TRAIN data; transform = apply scaling
X_test = sc.transform(X_test)                   # scale TEST data using the train mean & std (do NOT fit again)

from sklearn.metrics import accuracy_score      # import the function that measures accuracy
results = {}                                    # empty dictionary to store each model's accuracy

# ============================================================
# MODEL 1: Support Vector Machine (SVM)
# ============================================================
from sklearn.svm import SVC                     # import the SVM classifier
classifier = SVC()                              # create the model (default settings)
print(classifier)                               # print the model and its settings

classifier.fit(X_train, y_train)                # TRAIN: let the model learn from training data
y_pred = classifier.predict(X_test)             # PREDICT: ask the model to guess the category of test cars

print('\n'+'-'*20+'Accuracy Score on the Test set'+'-'*20)   # heading line
print("{:.0%}".format(accuracy_score(y_test, y_pred)))       # compare guesses with real answers, show as %
results['1. SVM'] = accuracy_score(y_test, y_pred)           # save the accuracy in the results dictionary

# ============================================================
# MODEL 2: Logistic Regression
# ============================================================
from sklearn.linear_model import LogisticRegression          # import Logistic Regression
classifier = LogisticRegression(max_iter=1000)  # create model; max_iter=1000 = allow up to 1000 learning steps
print(classifier)                               # print the model and its settings

classifier.fit(X_train, y_train)                # train the model
y_pred = classifier.predict(X_test)             # predict categories for test cars

print('\n'+'-'*20+'Accuracy Score on the Test set'+'-'*20)   # heading line
print("{:.0%}".format(accuracy_score(y_test, y_pred)))       # show accuracy in %
results['2. Logistic Regression'] = accuracy_score(y_test, y_pred)  # save accuracy

# ============================================================
# MODEL 3: Naive Bayes
# ============================================================
from sklearn.naive_bayes import GaussianNB      # import Gaussian Naive Bayes
classifier = GaussianNB()                       # create model (assumes each feature is independent)
print(classifier)                               # print the model

classifier.fit(X_train, y_train)                # train the model
y_pred = classifier.predict(X_test)             # predict test categories

print('\n'+'-'*20+'Accuracy Score on the Test set'+'-'*20)   # heading line
print("{:.0%}".format(accuracy_score(y_test, y_pred)))       # show accuracy in %
results['3. Naive Bayes'] = accuracy_score(y_test, y_pred)   # save accuracy

# ============================================================
# MODEL 4: Decision Tree
# ============================================================
from sklearn.tree import DecisionTreeClassifier # import Decision Tree
classifier = DecisionTreeClassifier(random_state=0)  # create model; random_state=0 gives the same tree every run
print(classifier)                               # print the model

classifier.fit(X_train, y_train)                # train the model (builds a flowchart of yes/no questions)
y_pred = classifier.predict(X_test)             # predict test categories

print('\n'+'-'*20+'Accuracy Score on the Test set'+'-'*20)   # heading line
print("{:.0%}".format(accuracy_score(y_test, y_pred)))       # show accuracy in %
results['4. Decision Tree'] = accuracy_score(y_test, y_pred) # save accuracy

# ============================================================
# MODEL 5: Random Forest
# ============================================================
from sklearn.ensemble import RandomForestClassifier  # import Random Forest
classifier = RandomForestClassifier(random_state=0)  # create model (many trees that vote together)
print(classifier)                               # print the model

classifier.fit(X_train, y_train)                # train all the trees
y_pred = classifier.predict(X_test)             # predict by majority vote of the trees

print('\n'+'-'*20+'Accuracy Score on the Test set'+'-'*20)   # heading line
print("{:.0%}".format(accuracy_score(y_test, y_pred)))       # show accuracy in %
results['5. Random Forest'] = accuracy_score(y_test, y_pred) # save accuracy

# ============================================================
# MODEL 6: K-Nearest Neighbors (KNN)
# ============================================================
from sklearn.neighbors import KNeighborsClassifier   # import KNN
classifier = KNeighborsClassifier(n_neighbors=5)     # create model; looks at the 5 most similar cars
print(classifier)                               # print the model

classifier.fit(X_train, y_train)                # "train" (KNN just stores the training data)
y_pred = classifier.predict(X_test)             # predict = majority category of the 5 nearest cars

print('\n'+'-'*20+'Accuracy Score on the Test set'+'-'*20)   # heading line
print("{:.0%}".format(accuracy_score(y_test, y_pred)))       # show accuracy in %
results['6. KNN'] = accuracy_score(y_test, y_pred)           # save accuracy

# ============================================================
# MODEL 7: Gradient Boosting
# ============================================================
from sklearn.ensemble import GradientBoostingClassifier  # import Gradient Boosting
classifier = GradientBoostingClassifier(random_state=0)  # create model (trees built one after another)
print(classifier)                               # print the model

classifier.fit(X_train, y_train)                # train: each new tree fixes the mistakes of the previous one
y_pred = classifier.predict(X_test)             # predict test categories

print('\n'+'-'*20+'Accuracy Score on the Test set'+'-'*20)   # heading line
print("{:.0%}".format(accuracy_score(y_test, y_pred)))       # show accuracy in %
results['7. Gradient Boosting'] = accuracy_score(y_test, y_pred)  # save accuracy

# ============================================================
# MODEL 8 (NEW): AdaBoost
# ============================================================
from sklearn.ensemble import AdaBoostClassifier # import AdaBoost
classifier = AdaBoostClassifier(random_state=0) # create model (many small trees, focus on wrongly predicted cars)
print(classifier)                               # print the model

classifier.fit(X_train, y_train)                # train: wrong predictions get more importance in the next round
y_pred = classifier.predict(X_test)             # predict test categories

print('\n'+'-'*20+'Accuracy Score on the Test set'+'-'*20)   # heading line
print("{:.0%}".format(accuracy_score(y_test, y_pred)))       # show accuracy in %
results['8. AdaBoost'] = accuracy_score(y_test, y_pred)      # save accuracy

# ============================================================
# MODEL 9 (NEW): MLP Neural Network
# ============================================================
from sklearn.neural_network import MLPClassifier    # import the neural network model
classifier = MLPClassifier(                     # create the neural network
    hidden_layer_sizes=(64, 32),                # 2 hidden layers: first has 64 neurons, second has 32
    max_iter=1000,                              # allow up to 1000 learning rounds
    random_state=0                              # same starting weights every run
)
print(classifier)                               # print the model

classifier.fit(X_train, y_train)                # train the network
y_pred = classifier.predict(X_test)             # predict test categories

print('\n'+'-'*20+'Accuracy Score on the Test set'+'-'*20)   # heading line
print("{:.0%}".format(accuracy_score(y_test, y_pred)))       # show accuracy in %
results['9. MLP Neural Network'] = accuracy_score(y_test, y_pred)  # save accuracy

# ============================================================
# FINAL COMPARISON of all 9 models
# ============================================================
print('\n' + '='*13 + ' MODEL COMPARISON (Accuracy) ' + '='*13)   # heading for the final table
for name, score in sorted(results.items(), key=lambda x: x[1], reverse=True):  # go through models, highest accuracy first
    print(f"{name:<25}: {score:.2%}")           # print model name (left aligned) and its accuracy in %

print("\nBest Model:", max(results, key=results.get))   # print the model with the highest accuracy (first one if tied)