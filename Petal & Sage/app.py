from flask import Flask, render_template, request, redirect, url_for
import pandas as pd
import re
import pickle
import uuid
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

app = Flask(__name__)

# load trained model and vectorizer from M1 and M2 dataset
with open(BASE_DIR / "combined_count_model.pkl", "rb") as file:
     recommendation_model = pickle.load(file)

with open(BASE_DIR / "combined_count_vectorizer.pkl", "rb") as file:
     recommendation_vectorizer = pickle.load(file)

data = pd.read_csv(BASE_DIR / "demo_clothing_reviews.csv")

new_reviews_file = BASE_DIR / "new_reviews.csv"

# load M1 review preprocessing resources
with open(BASE_DIR / "review_preprocessing.pkl", "rb") as file:
     review_preprocessing = pickle.load(file)

stopwords = review_preprocessing["stopwords"]
rare_words = review_preprocessing["rare_words"]
top_20_words = review_preprocessing["top_20_words"]

def preprocess_review(review):
    """Preprocess review text using the Milestone I pipeline."""

    token_pattern = r"[a-zA-Z]+(?:[-'][a-zA-Z]+)?"

    tokens = re.findall(token_pattern, review.lower())

    tokens = [token for token in tokens if len(token) > 1]

    tokens = [token for token in tokens if token not in stopwords]

    tokens = [token for token in tokens if token not in rare_words]

    tokens = [token for token in tokens if token not in top_20_words]

    return " ".join(tokens)

# create one record for each unqiue item
items = (
    data[
        [
            "Clothing ID",
            "Clothes Title",
            "Clothes Description",
            "Division Name",
            "Department Name",
            "Class Name"
        ]
    ]
    .drop_duplicates(subset = "Clothing ID")
    .reset_index(drop = True)
)

def normalise_word(word):
    """Convert common plural clothing words to a comparable singular form."""

    word = word.lower().strip()

    word = re.sub(r"[^a-z]", "", word)

    if word.endswith("ies") and len(word) > 3:
        return word[:-3] + "y"

    if word.endswith("sses"):
        return word[:-2]

    if word.endswith("ses"):
            return word[:-2]

    if word.endswith("s") and not word.endswith("ss"):
         return word[:-1]

    return word

def match_search(text, query):
     """Return True when every query word matches a word in the item text."""

     text_words = re.findall(r"[a-zA-Z]+", str(text).lower())
     query_words = re.findall(r"[a-zA-Z]+", query.lower())

     normalised_text = [normalise_word(word) for word in text_words]
     normalised_query = [normalise_word(word) for word in query_words]

     return all(word in normalised_text for word in normalised_query)

@app.route("/")
def home():
     """Display clothing items and handle keyword searches."""

     query = request.args.get("q", "").strip()

     category = request.args.get("category", "").strip()

     if query:
          matched_items = []

          for _, item in items.iterrows():
               searchable_text = (
                    f'{item["Clothes Title"]} '
                    f'{item["Clothes Description"]} '
                    f'{item["Class Name"]}'
               )

               if match_search(searchable_text, query):
                    matched_items.append(item.to_dict())

     else:
          matched_items = items.to_dict("records")

     if category:
          matched_items = [
               item for item in matched_items
               if item["Department Name"] == category
          ]

     categories = sorted(data["Department Name"].dropna().unique())

     return render_template(
          "index.html",
          items=matched_items,
          query=query,
          result_count=len(matched_items),
          categories=categories,
          selected_category=category
     )

@app.route("/item/<int:clothing_id>", methods=["GET", "POST"])
def item_detail(clothing_id):
     """Display the details and existing reviews for one clothing item."""

     # find selected item
     item_rows = data[data["Clothing ID"] == clothing_id]

     # check whether clothing item exists
     if item_rows.empty:
          return "Clothing item not found", 404

     prediction = None
     review_title = None
     review_text = None
     rating = None

     if request.method == "POST":
          action = request.form.get("action")

          if action == "predict":
               review_title = request.form.get("review_title", "").strip()
               review_text = request.form.get("review_text", "").strip()
               rating = request.form.get("rating", "").strip()

               if not review_title or not review_text or rating not in {"1", "2", "3", "4", "5"}:
                    return "Invalid review submission", 400

               processed_review = preprocess_review(review_text)

               title_tokens = re.findall(r"[a-zA-Z]+(?:[-'][a-zA-Z]+)?", review_title.lower())

               processed_title = " ".join(title_tokens)

               combined_review = f"{processed_title} {processed_review}".strip()

               review_vector = recommendation_vectorizer.transform([combined_review])

               prediction = recommendation_model.predict(review_vector)[0]

          elif action == "confirm":
               review_title = request.form.get("review_title", "").strip()
               review_text = request.form.get("review_text", "").strip()
               rating = request.form.get("rating", "").strip()
               final_recommendation = request.form.get("final_recommendation", "").strip()

               if (
                    not review_title
                    or not review_text
                    or rating not in {"1", "2", "3", "4", "5"}
                    or final_recommendation not in {"0", "1"}
               ):
                    return "Invalid review confirmation", 400

               review_id = uuid.uuid4().hex

               new_review = pd.DataFrame([{
                    "Review ID": review_id,
                    "Clothing ID": clothing_id,
                    "Title": review_title,
                    "Review Text": review_text,
                    "Rating": int(rating),
                    "Recommended IND": int(final_recommendation),
                    "Positive Feedback Count": 0
               }])

               new_review.to_csv(
                    new_reviews_file,
                    mode="a",
                    header=not new_reviews_file.exists(),
                    index=False
               )

               return redirect(url_for("review_detail", review_id=review_id))

     first_row = item_rows.iloc[0]

     item = {
          "Clothing ID": clothing_id,
          "Clothes Title": first_row["Clothes Title"],
          "Clothes Description": first_row["Clothes Description"],
          "Division Name": first_row["Division Name"],
          "Department Name": first_row["Department Name"],
          "Class Name": first_row["Class Name"]
     }

     # get all existing reviews for this item
     reviews = item_rows[
          [
               "Title",
               "Review Text",
               "Rating",
               "Recommended IND",
               "Positive Feedback Count"
          ]
     ].to_dict("records")

     if new_reviews_file.exists():
          new_reviews = pd.read_csv(new_reviews_file)

          item_new_reviews = new_reviews[new_reviews["Clothing ID"] == clothing_id]

          new_review_records = item_new_reviews[
               [
                    "Review ID",
                    "Title",
                    "Review Text",
                    "Rating",
                    "Recommended IND",
                    "Positive Feedback Count"
               ]
          ].to_dict("records")

          reviews = new_review_records + reviews

     return render_template(
          "item.html",
          item = item,
          reviews = reviews,
          prediction = prediction,
          review_title = review_title,
          review_text = review_text,
          rating = rating
     )

@app.route("/review/<review_id>")
def review_detail(review_id):
     """Display a newly created review using its unique URL."""

     if not new_reviews_file.exists():
          return "Review not found", 404

     new_reviews = pd.read_csv(new_reviews_file)

     matched_review = new_reviews[new_reviews["Review ID"] == review_id]

     if matched_review.empty:
          return "Review not found", 404

     review = matched_review.iloc[0].to_dict()

     return render_template("review.html", review=review)

if __name__ == "__main__":
    app.run(debug = True)
