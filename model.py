from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
    classification_report,
    ConfusionMatrixDisplay
)

import matplotlib.pyplot as plt


def train(df):


    # Features and Target
   
    X = df.drop("Attack", axis=1)
    y = df["Attack"]

    
    # Train-Test Split
   
    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42
    )

   
    # Random Forest Model
    
    model = RandomForestClassifier(
        n_estimators=100,
        random_state=42
    )

    model.fit(X_train, y_train)

    
    # Prediction
    
    pred = model.predict(X_test)

    
    # Evaluation
    
    acc = accuracy_score(y_test, pred)
    pre = precision_score(y_test, pred, average="weighted", zero_division=0)
    rec = recall_score(y_test, pred, average="weighted", zero_division=0)
    f1 = f1_score(y_test, pred, average="weighted", zero_division=0)

    
    print("MODEL EVALUATION")
    

    print("Accuracy :", round(acc,4))
    print("Precision:", round(pre,4))
    print("Recall   :", round(rec,4))
    print("F1 Score :", round(f1,4))

    print("\nConfusion Matrix\n")

    cm = confusion_matrix(y_test, pred)

    print(cm)

    print("\nClassification Report\n")

    print(classification_report(y_test, pred, zero_division=0))

    
    # Graph 1

    
    fig1, ax1 = plt.subplots(figsize=(6,6))

    ConfusionMatrixDisplay(
        confusion_matrix=cm
    ).plot(ax=ax1, cmap="Blues")

    ax1.set_title("Confusion Matrix")

   
    # Graph 2
   
   
    fig2, ax2 = plt.subplots(figsize=(10,6))

    importance = model.feature_importances_

    ax2.bar(X.columns, importance)

    ax2.set_title("Feature Importance")

    ax2.set_xlabel("Features")

    ax2.set_ylabel("Importance")

    plt.setp(ax2.get_xticklabels(), rotation=45)

   
    # Graph 3
   
   

    fig3, ax3 = plt.subplots(figsize=(6,6))

    attack_count = df["Attack"].value_counts()

    ax3.pie(
        attack_count,
        labels=attack_count.index,
        autopct="%1.1f%%",
        startangle=90
    )

    ax3.set_title("Attack Distribution")

   
    # Graph 4
    

  
    fig4, ax4 = plt.subplots(figsize=(5,5))

    ax4.bar(
        ["Random Forest"],
        [acc*100]
    )

    ax4.set_ylim(0,100)

    ax4.set_ylabel("Accuracy (%)")

    ax4.set_title("Model Accuracy")

    print("\nGraphs Created Successfully!")

   
    plt.show()

    print("\n TRAINING COMPLETED\n")

    return model
