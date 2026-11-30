
# 🌸 Petal & Sage — NLP & Machine Learning Web Application

*Where every style blossoms.*

An end-to-end natural language processing (NLP) and machine learning web application built using Python and Flask to predict customer recommendations from clothing reviews.

## 📌 Project Overview

Petal & Sage is a clothing boutique web application developed as part of the Master of Data Science at RMIT University.

The application allows users to browse clothing products, search and filter items, view customer reviews, and submit new reviews.

A trained Logistic Regression classifier analyses review titles and descriptions to predict whether a customer would recommend a clothing item.

The project demonstrates the integration of text preprocessing, feature engineering, machine learning, and web application development into an interactive user-facing application.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python 3.12 | Application logic and NLP |
| Flask | Web application framework |
| pandas | Data manipulation and CSV management |
| NumPy | Numerical operations and embeddings |
| scikit-learn | Feature extraction and classification |
| SciPy | Sparse numerical representations |
| Regular Expressions | Text tokenisation and preprocessing |
| Pickle | Model and preprocessing serialisation |
| HTML & CSS | User interface development |
| Jupyter Notebook | Model experimentation and evaluation |

## ✨ Key Features

### Product Browsing and Search

- Browse clothing products.
- Filter products by department.
- Search for products using normalised keywords.
- View product information and existing customer reviews.

### Machine Learning Recommendation Prediction

- Submit a review title, description, and rating.
- Generate a recommendation prediction using a trained classifier.
- Predict whether a customer would recommend a clothing item based on their written review.

### Human-in-the-Loop Prediction

Users can accept or override the model's prediction before submitting their review.

This allows users to retain control over the final recommendation.

### Persistent Review Storage

Confirmed reviews are saved to a CSV file with unique review identifiers.

Reviews remain accessible through dedicated review pages after restarting the application.

## 🧠 Machine Learning Pipeline

### 1. Text Preprocessing

The NLP pipeline prepares customer reviews for machine learning through:

- Text normalisation and lowercasing
- Regex-based tokenisation
- Removal of single-character tokens
- Stopword removal
- Rare-word filtering
- Removal of the 20 most frequent words by document frequency
- Vocabulary construction

### 2. Feature Engineering

Three text representation techniques were investigated.

**CountVectorizer**

Converts text into sparse numerical vectors representing word frequencies.

**Unweighted GloVe Embeddings**

Generates dense document representations by averaging pre-trained word embeddings.

**TF-IDF-Weighted GloVe Embeddings**

Constructs weighted document embeddings that emphasise relatively distinctive words.

Each representation was evaluated using:

1. Review descriptions
2. Review titles
3. Combined titles and descriptions

This resulted in nine machine learning configurations.

### 3. Model Training and Evaluation

Logistic Regression classifiers were trained and evaluated using an 80/20 stratified train-test split.

Performance was assessed using:

- Accuracy
- Precision
- Recall
- F1-score

The selected model used CountVectorizer features derived from combined review titles and descriptions.

### 📊 Model Performance

| Metric | Test Performance |
|---|---|
| Accuracy | 90.06% |
| F1-score | 93.99% |

These results reflect the original coursework evaluation. Additional validation would be needed to establish generalisation to new customer reviews.

The trained classifier, fitted vectorizer, and preprocessing resources were serialised and integrated into the Flask application.

## ⚙️ Application Workflow

1. A user selects a clothing product.
2. The user submits a review title, description, and rating.
3. The application preprocesses the review text.
4. The fitted CountVectorizer transforms the text into numerical features.
5. The Logistic Regression model predicts a recommendation.
6. The user accepts or overrides the prediction.
7. The confirmed review is saved and displayed.

This workflow demonstrates how a trained machine learning model can be integrated into a practical web application.

## 📁 Repository Structure

```text
petal-sage-nlp/
├── README.md
├── .gitignore
├── screenshots/
│   ├── homepage.png
│   ├── product-page.png
│   ├── prediction.png
│   └── confirmed-review.png
└── Petal & Sage/
    ├── app.py
    ├── requirements.txt
    ├── combined_count_model.pkl
    ├── combined_count_vectorizer.pkl
    ├── review_preprocessing.pkl
    ├── templates/
    ├── static/
    └── new_reviews.csv
```

The original application also uses a clothing review dataset.

The dataset is not included in the public repository pending confirmation of redistribution permissions.

## 🚀 Getting Started

### Prerequisites

- Python 3.12
- pip
- Git
- Compatible clothing review data
- Required trained model and preprocessing resources

### 1. Clone the Repository

```bash
git clone https://github.com/laineolivar/petal-sage-nlp.git
cd petal-sage-nlp
cd "Petal & Sage"
```

### 2. Create a Virtual Environment

```bash
python3 -m venv .venv
```

Activate the environment.

**macOS/Linux:**

```bash
source .venv/bin/activate
```

**Windows (PowerShell):**

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Prepare Application Resources

The original application expects:

- A compatible clothing review dataset
- The trained Logistic Regression model
- The fitted CountVectorizer
- The saved preprocessing resources

The original coursework dataset is not publicly distributed with this repository.

A compatible, appropriately licensed dataset must be provided before the original application can run successfully.

The application may require additional configuration if a replacement dataset has a different structure.

### 5. Run the Application

Once the required resources are available:

```bash
python app.py
```

Open the application in your browser:

http://127.0.0.1:5000

**Note:** The application has not been independently verified to run from a clean clone without the original dataset.

## 🖼️ Application Demonstration

### Homepage

Browse the clothing catalogue and search for products.

![Petal and Sage Homepage](screenshots/homepage.png)

### Product Details

View clothing information and customer reviews.

![Product Details](screenshots/product-page.png)

### Recommendation Prediction

Submit a review and receive a machine learning recommendation prediction.

![Recommendation Prediction](screenshots/prediction.png)

### Confirmed Review

Accept or override the prediction before saving the review.

![Confirmed Review](screenshots/confirmed-review.png)

## 👩‍💻 My Contributions

This project was completed across two development milestones.

### Milestone I — NLP and Machine Learning

- Developed a text preprocessing pipeline using regular expressions and vocabulary filtering.
- Constructed sparse count vectors and dense GloVe document embeddings.
- Implemented TF-IDF-weighted document embeddings.
- Trained and evaluated nine Logistic Regression model configurations.
- Compared model performance and selected a classifier for integration.
- Saved the trained model and preprocessing resources for application use.

### Milestone II — Web Application Development

- Designed and implemented the Flask-based clothing boutique application.
- Developed product browsing, filtering, and keyword search functionality.
- Integrated the trained classifier into the review submission workflow.
- Implemented prediction confirmation and override functionality.
- Developed persistent CSV-based review storage with unique identifiers.
- Created the frontend interface using HTML and CSS.

## 💡 Key Skills Demonstrated

- Natural Language Processing
- Text preprocessing and feature engineering
- Supervised machine learning
- Model evaluation and comparison
- Sparse and dense text representations
- Python programming
- Flask web development
- HTML and CSS
- Data persistence
- Machine learning integration
- User-centred application design

## 📚 Lessons Learned

This project provided practical experience in developing an end-to-end machine learning application.

Key learning outcomes included:

- Understanding differences between sparse and dense text representations.
- Comparing machine learning configurations using classification metrics.
- Maintaining consistency between training and inference preprocessing.
- Integrating trained models into interactive applications.
- Developing user-facing functionality around machine learning predictions.
- Understanding the importance of preventing data leakage during model evaluation.

## 🔮 Future Improvements

Potential improvements include:

- Implementing stratified k-fold cross-validation.
- Investigating possible overfitting and data leakage.
- Expanding model evaluation to unseen customer reviews.
- Introducing automated unit and integration tests.
- Replacing CSV-based review storage with SQLite.
- Improving error handling and input validation.
- Supporting a publicly redistributable demonstration dataset.
- Deploying the application for an accessible live demonstration.

## 🎓 Academic Context

Developed as part of **COSC2820 — Advanced Programming for Data Science**, Master of Data Science, RMIT University (2026).

This project demonstrates the practical application of natural language processing, supervised machine learning, and software development.

Original assessment materials and third-party datasets remain subject to their respective academic and licensing requirements.

## 👩‍💻 Author

**Ghislaine Olivar**

Master of Data Science  
RMIT University
