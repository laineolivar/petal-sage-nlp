
# 🌸 Petal & Sage — NLP & Machine Learning Web Application

*Where every style blossoms.*

An end-to-end Natural Language Processing (NLP) and machine learning web application built with Python and Flask to predict customer recommendations from clothing reviews.

## 📌 Project Overview

Petal & Sage is a clothing boutique web application developed as part of the Master of Data Science at RMIT University.

The application allows users to browse clothing products, search and filter items, view customer reviews, and submit new reviews.

A trained Logistic Regression classifier analyses review titles and descriptions to predict whether a customer would recommend a clothing item.

The project demonstrates the integration of data preprocessing, feature engineering, machine learning, and web development into an interactive user-facing application.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python 3.12 | Application logic and NLP |
| Flask | Web application framework |
| pandas | Data manipulation and CSV management |
| NumPy | Numerical operations and embeddings |
| scikit-learn | Feature extraction and classification |
| SciPy | Sparse numerical representations |
| Regex | Text tokenisation and preprocessing |
| Pickle | Model and preprocessing serialisation |
| HTML & CSS | Frontend development |
| Jupyter Notebook | Model experimentation and evaluation |

## ✨ Key Features

### Product Browsing and Search

- Browse clothing products.
- Filter products by department.
- Search using normalised keywords.
- View product descriptions and existing customer reviews.

### Machine Learning Recommendation Prediction

- Submit a review title, description, and rating.
- Generate a recommendation prediction using a trained classifier.
- Predict whether a customer would recommend the selected item.

### Human-in-the-Loop Prediction

Users can accept or override the model's recommendation prediction before submitting their review.

This allows users to retain control over their final recommendation.

### Persistent Review Storage

Confirmed reviews are saved to a CSV file with unique review identifiers.

Reviews remain accessible through dedicated review pages after restarting the application.

## 🧠 Machine Learning Pipeline

### 1. Text Preprocessing

The NLP pipeline prepares customer reviews using:

- Text normalisation and lowercasing
- Regex-based tokenisation
- Removal of single-character tokens
- Stopword removal
- Rare-word filtering
- Removal of the 20 most frequent words by document frequency
- Vocabulary construction

### 2. Feature Engineering

Three text representation techniques were investigated:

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

These results reflect the original coursework evaluation conducted using the original dataset.

They do not represent performance on the synthetic demonstration dataset.

Further validation would be required to establish model generalisation to new customer reviews.

The trained classifier, fitted vectorizer, and preprocessing resources were serialised and integrated into the Flask application.

## ⚙️ Application Workflow

1. A user selects a clothing product.
2. The user enters a review title, description, and rating.
3. The application preprocesses the review text.
4. The fitted CountVectorizer transforms the text into numerical features.
5. The trained Logistic Regression model predicts a recommendation.
6. The user accepts or overrides the prediction.
7. The confirmed review is saved and displayed.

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
    ├── demo_clothing_reviews.csv
    ├── combined_count_model.pkl
    ├── combined_count_vectorizer.pkl
    ├── review_preprocessing.pkl
    ├── new_reviews.csv
    ├── templates/
    └── static/
```

## 📊 Demonstration Dataset

This repository includes `demo_clothing_reviews.csv`, a small synthetic dataset created specifically to demonstrate the application's functionality.

The dataset contains:

- 6 fictional clothing products
- 12 synthetic customer reviews
- Positive and negative review examples
- Clothing descriptions and department classifications
- Product identifiers and recommendation labels

The synthetic data follows the structure expected by the Flask application.

### Data Privacy and Attribution

The original university-provided coursework dataset is excluded from public distribution.

All examples in `demo_clothing_reviews.csv` are fictional and were independently generated for demonstration purposes.

The trained model and preprocessing resources originate from the original coursework experiments.

**Important:** The reported model evaluation metrics were obtained from the original dataset, not the synthetic demonstration data.

## 🚀 Getting Started

### Prerequisites

- Python 3.12
- pip
- Git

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

### 4. Configure the Demonstration Dataset

Ensure `demo_clothing_reviews.csv` is located in the same directory as `app.py`.

The application should load the demonstration dataset using:

```python
data = pd.read_csv(BASE_DIR / "demo_clothing_reviews.csv")
```

The original coursework dataset is not required for the demonstration catalogue.

### 5. Run the Application

```bash
python app.py
```

Open the application in your browser:

http://127.0.0.1:5000

The application uses the saved classifier and preprocessing resources to generate recommendation predictions.

**Note:** The demonstration dataset has been checked against the application's expected columns, but the complete application has not yet been independently tested from a clean clone.

## 🖼️ Application Demonstration

### Homepage

Browse the clothing catalogue and search for products.

![Petal & Sage Homepage](screenshots/homepage.png)

### Product Details

View clothing information and existing customer reviews.

![Product Details](screenshots/product-page.png)

### Recommendation Prediction

Submit a review and receive a machine learning recommendation prediction.

![Recommendation Prediction](screenshots/prediction.png)

### Confirmed Review

Accept or override the prediction before saving the review.

![Confirmed Review](screenshots/confirmed-review.png)

## 👩‍💻 My Contributions

This project was developed across two milestones.

### Milestone I — NLP and Machine Learning

- Developed a text preprocessing pipeline using regular expressions and vocabulary filtering.
- Constructed sparse count vectors and dense GloVe document embeddings.
- Implemented TF-IDF-weighted document embeddings.
- Trained and evaluated nine Logistic Regression model configurations.
- Compared model performance and selected a classifier for integration.
- Serialised the trained model and preprocessing resources.

### Milestone II — Web Application Development

- Designed and developed the Flask-based clothing boutique application.
- Implemented product browsing, category filtering, and keyword search.
- Integrated the trained machine learning classifier into the review submission workflow.
- Implemented prediction confirmation and override functionality.
- Developed persistent CSV-based review storage using unique identifiers.
- Designed the website interface using HTML and CSS.

## 💡 Key Skills Demonstrated

- Natural Language Processing
- Text preprocessing and feature engineering
- Supervised machine learning
- Model evaluation
- Sparse and dense text representations
- Python programming
- Flask web development
- HTML and CSS
- Data persistence
- Machine learning integration

## 📚 Lessons Learned

This project provided practical experience developing an end-to-end machine learning application.

Key learning outcomes included:

- Understanding the trade-offs between sparse and dense text representations.
- Evaluating alternative machine learning configurations.
- Maintaining consistency between training and inference preprocessing.
- Integrating trained classifiers into interactive applications.
- Designing user-facing applications that incorporate human feedback.
- Recognising the importance of robust evaluation and preventing data leakage.

## 🔮 Future Improvements

Potential improvements include:

- Implementing stratified k-fold cross-validation.
- Investigating possible model overfitting.
- Evaluating performance on additional unseen customer reviews.
- Introducing automated unit and integration tests.
- Replacing CSV-based review storage with SQLite.
- Improving error handling and input validation.
- Expanding the demonstration product catalogue.
- Deploying the application to a cloud platform.

## 🎓 Academic Context

Developed as part of **COSC2820 — Advanced Programming for Data Science**, Master of Data Science, RMIT University (2026).

This project demonstrates the practical application of natural language processing, machine learning, and software development.

The public repository contains independently developed application code, demonstration data, and project documentation.

Original university-provided datasets, assessment instructions, and restricted teaching materials are excluded.

## 👩‍💻 Author

**Ghislaine Olivar**

Master of Data Science  
RMIT University
