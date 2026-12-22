# 🎬 MovieIQ – Movie Data Analysis and Success Prediction

## 1. Project Overview

MovieIQ is a Python-based data analysis and machine learning project developed to analyze movie performance and predict whether a movie is successful or unsuccessful.

The project explores different movie attributes, such as budget, revenue, popularity, runtime, vote average, and genre, to understand the factors associated with movie success.

It combines Exploratory Data Analysis (EDA), statistical testing, machine learning, and an interactive Streamlit dashboard to turn movie data into meaningful insights and predictions.

## 2. Project Objectives

The main objectives of this project are:

- To understand and analyze movie data.
- To clean and prepare the dataset for analysis.
- To identify patterns and relationships between movie features.
- To study the factors associated with movie success.
- To perform statistical tests and interpret their results.
- To build a machine learning model for predicting movie success.
- To develop an interactive dashboard where users can explore movie data and make predictions.

## 3. Technologies and Libraries Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Pandas | Data manipulation and analysis |
| NumPy | Numerical operations |
| Matplotlib | Data visualization |
| Seaborn | Statistical data visualization |
| Scikit-learn | Machine learning and model evaluation |
| SciPy | Statistical hypothesis testing |
| Streamlit | Interactive dashboard development |
| Joblib | Saving and loading the trained model |
| Jupyter Notebook | Data analysis and project development |

## 4. Project Workflow

### Stage 1 – Data Collection and Understanding

The movie dataset is loaded and examined to understand its structure, columns, data types, and available records.

This stage helps identify the information available for further analysis.

### Stage 2 – Exploratory Data Analysis (EDA)

Exploratory Data Analysis is performed to understand movie characteristics and discover patterns in the dataset.

The analysis includes:

- Understanding the distribution of movie features.
- Exploring budget and revenue relationships.
- Examining movie popularity and vote average.
- Analyzing movie genres.
- Studying relationships between different numerical features.
- Identifying features that may be related to movie success.

Visualizations are used to make the findings easier to understand.

### Stage 3 – Statistical Testing

Statistical tests are performed to examine whether selected movie features have significant relationships or differences.

The following tests are used:

**1. T-Test**

A T-Test is performed to check whether the average popularity differs significantly between successful and unsuccessful movies.

**2. Chi-Square Test**

A Chi-Square test is performed to examine whether there is a significant association between primary movie genre and movie success.

The p-values are interpreted using a significance level of 0.05.

### Stage 4 – Predictive Modeling

A Random Forest Classifier is developed to predict movie success.

The selected input features are:

- Budget
- Popularity
- Runtime
- Vote Average
- Primary Genre

The target variable is `success`.

The dataset is divided into training and testing sets using an 80:20 split.

The trained model is evaluated using:

- Accuracy
- Precision
- Recall
- Confusion Matrix

Feature importance is also examined to understand which input features contribute most to the model's predictions.

### Stage 5 – Streamlit Dashboard and Deployment

An interactive dashboard is developed using Streamlit.

The dashboard includes:

**1. Interactive Filters**
- Genre selection.
- Minimum vote average filter.

**2. Movie Data Exploration**
- Display of filtered movie records.
- Total number of movies after filtering.

**3. EDA Visualization**
- Budget versus revenue scatter plot.

**4. Statistical Testing Results**
- T-Test p-value.
- Chi-Square test p-value.

**5. Movie Success Prediction**

Users can enter movie details such as budget, popularity, runtime, vote average, and genre.

The trained Random Forest model uses these inputs to predict whether the movie is successful or unsuccessful.

## 5. Machine Learning Model

The project uses a Random Forest Classifier.

Random Forest is an ensemble learning algorithm that combines predictions from multiple decision trees to generate a final prediction.

The model predicts one of two classes:

- `1` – Successful Movie
- `0` – Unsuccessful Movie

The trained model and its feature names are saved using Joblib and loaded into the Streamlit application for prediction.

## 6. Project Files

| File Name | Description |
|---|---|
| `MovieIQ.py` | Main Streamlit application |
| `movies.csv` | Movie dataset |
| `requirements.txt` | Required Python libraries |
| `movie_success_model.pkl` | Saved Random Forest model and feature names |
| `README.md` | Project documentation |

## 7. Installation and Execution

Follow these steps to run the project locally.

### Step 1 – Clone the Repository

```bash
git clone https://github.com/Krishi6104/MovieIQ.git
```

### Step 2 – Open the Project Folder

```bash
cd MovieIQ
```

### Step 3 – Install Required Libraries

```bash
pip install -r requirements.txt
```

### Step 4 – Run the Streamlit Application

```bash
streamlit run MovieIQ.py
```

The MovieIQ dashboard will open in your web browser.

## 8. Key Learning Outcomes

Through this project, the following concepts and skills are applied:

- Data cleaning and preprocessing.
- Exploratory Data Analysis.
- Data visualization and interpretation.
- Statistical hypothesis testing.
- Machine learning model development.
- Model evaluation and feature importance.
- Building interactive dashboards using Streamlit.
- Saving and loading machine learning models.

## 9. Future Improvements

Possible future improvements include:

- Adding more interactive visualizations.
- Exploring additional movie-related features.
- Improving model performance and prediction quality.
- Adding more advanced filtering options.
- Deploying the application for public access.

## 10. Author

**Krishi Patel**

GitHub: https://github.com/Krishi6104

**Project:** MovieIQ – Movie Data Analysis and Success Prediction
