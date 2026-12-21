# Cyberbullying-and-Hate-Speech-Detection-Using-DistilBERT
An NLP-based cyberbullying and hate speech detection system using DistilBERT, Python, and Flask. Classifies harmful text into multiple categories and supports real-time predictions, automated moderation, and temporary user restrictions.
# Cyberbullying and Hate Speech Detection Using DistilBERT

### NLP-Based Text Classification and Automated Content Moderation System

## 1. Project Overview

Cyberbullying and hate speech have become major challenges on social media platforms, negatively affecting online communication and user safety.

This project presents a deep learning-based cyberbullying and hate speech detection system using DistilBERT (Distilled Bidirectional Encoder Representations from Transformers) and Natural Language Processing (NLP).

The system analyzes user-generated text and classifies it into different categories of harmful and non-harmful content.

A Flask-based web application provides an interactive interface for real-time text classification. The system also incorporates an automated moderation mechanism that generates warnings and supports temporary user restrictions when harmful content is detected.

The primary objective is to promote safer online communication through intelligent text classification and automated content moderation.

---

## 2. Project Objectives

- Detect cyberbullying and hate speech using NLP techniques.
- Classify text into multiple categories.
- Implement a DistilBERT-based deep learning model.
- Provide real-time predictions through a Flask web application.
- Develop an automated content moderation system.
- Generate warnings when harmful content is detected.
- Implement temporary user restrictions.
- Improve online communication safety.

---

## 3. Key Features

- **Cyberbullying Detection:** Identifies potentially harmful text.
- **Hate Speech Classification:** Classifies text into multiple categories.
- **DistilBERT Model:** Uses transformer-based deep learning for text classification.
- **Real-Time Prediction:** Processes user input through a Flask application.
- **Automated Moderation:** Applies predefined rules based on model predictions.
- **Warning System:** Displays alerts when harmful content is identified.
- **Temporary Restrictions:** Supports time-based access restrictions.
- **User-Friendly Interface:** Provides an interactive web interface using HTML and CSS.

---

## 4. Technologies Used

| Technology | Purpose |
|------------|---------|
| Python | Programming Language |
| DistilBERT | Deep Learning Model |
| NLP | Text Processing |
| Hugging Face Transformers | Transformer Model Implementation |
| Pandas | Dataset Preprocessing |
| Scikit-learn | Model Evaluation |
| Flask | Backend Web Framework |
| HTML | Frontend Structure |
| CSS | Frontend Styling |
| Jupyter Notebook | Model Development |
| VS Code | Application Development |

---

## 5. Dataset Description

The project uses a labeled text dataset for multiclass cyberbullying detection.

**Dataset Name:** `cb_multi_labeled_balanced.csv`

**Total Records:** 99,990

### Dataset Columns

- `text`: User-generated text.
- `label`: Corresponding classification category.

### Classification Categories

| Category | Number of Records |
|----------|-------------------|
| Not Cyberbullying | 50,000 |
| Ethnicity/Race | 17,000 |
| Gender/Sexual | 17,000 |
| Religion | 15,990 |
| **Total** | **99,990** |

The dataset contains four classification categories. The class distribution is not perfectly balanced.

---

## 6. Model Architecture

The project uses DistilBERT, a lightweight transformer-based language model designed for efficient natural language understanding.

**Base Model:** `distilbert-base-uncased`

### System Architecture

![Model Architecture](images/modules.png)
### Model Workflow

**Step 1: Data Collection**

Load the labeled cyberbullying dataset.

**Step 2: Data Preprocessing**

Prepare text data for classification.

**Step 3: Tokenization**

Convert text into tokens using the DistilBERT tokenizer.

**Step 4: Model Training**

Fine-tune the DistilBERT model for multiclass classification.

**Step 5: Model Evaluation**

Evaluate model performance using:

- Accuracy
- Precision
- Recall
- F1-Score
- Confusion Matrix

**Step 6: Prediction**

Use the trained model to classify new user-generated text.

**Step 7: Content Moderation**

Apply moderation rules based on the predicted category.

---

## 7. Installation and Setup

### Step 1: Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/cyberbullying-hate-speech-detection-distilbert.git
```

### Step 2: Navigate to the Project Directory

```bash
cd cyberbullying-hate-speech-detection-distilbert
```

### Step 3: Create a Virtual Environment

```bash
python -m venv venv
```

### Step 4: Activate the Environment

For Windows:

```bash
venv\Scripts\activate
```

For Linux/macOS:

```bash
source venv/bin/activate
```

### Step 5: Install Required Libraries

After adding a verified `requirements.txt` file for the project, run:

```bash
pip install -r requirements.txt
```

### Step 6: Prepare the Trained Model

Ensure that the fine-tuned DistilBERT model and tokenizer are available in the locations expected by the application.

If the trained model is unavailable, run the project's training notebook or script first.

### Step 7: Run the Flask Application

If the Flask application is named `app.py`, execute:

```bash
python app.py
```

### Step 8: Open the Web Application

Open your browser and navigate to:

```text
http://127.0.0.1:5000/
```

**Note:** These are standard setup instructions. The exact training and application commands must be verified against the actual Python source files.

---

## 8. How the System Works

1. The user enters text into the web application.
2. The Flask backend receives the input.
3. The input text undergoes preprocessing.
4. The DistilBERT tokenizer converts the text into tokens.
5. The trained model predicts the text category.
6. The predicted category is displayed to the user.
7. The moderation system determines whether additional action is required.
8. If harmful content is detected, the system can generate a warning and apply a temporary restriction.

---

## 9. Model Performance

According to the project evaluation presentation, the DistilBERT model achieved the following reported results:

| Evaluation Metric | Reported Result |
|-------------------|-----------------|
| Accuracy | Approximately 99.6% |
| Precision | Close to 1.00 |
| Recall | Close to 1.00 |
| F1-Score | Close to 1.00 |

The confusion matrix presented in the project review indicates relatively few classification errors.

**Note:** These results are taken from the project presentation and have not been independently reproduced. Additional testing on unseen data is recommended to assess generalization.

---

## 10. Automated Moderation System

The project incorporates a restriction mechanism to discourage repeated harmful behavior.

### Moderation Process

**Safe Content**

- Text is classified as non-cyberbullying.
- Normal interaction continues.

**Harmful Content**

- The system identifies the predicted harmful category.
- A warning message is displayed.
- Temporary restriction rules may be applied.
- The project presentation describes example restriction durations of 2–4 hours.

Automated moderation may produce incorrect classifications. Human review is recommended before applying restrictions in real-world applications.

---

## 11. Suggested Project Structure

```text
Cyberbullying-Hate-Speech-Detection/
|
|-- README.md
|
|-- requirements.txt
|
|-- app.py
|
|-- data/
|   |-- cb_multi_labeled_balanced.csv
|
|-- notebooks/
|   |-- training.ipynb
|
|-- templates/
|   |-- index.html
|
|-- static/
|   |-- style.css
|
|-- models/
|   |-- trained_model/
|
|-- results/
    |-- accuracy.png
    |-- confusion_matrix.png
```

This is a recommended structure. File names and directories should be adjusted to match the actual implementation.

---

## 12. Challenges and Solutions

| Challenges | Solutions |
|------------|-----------|
| Processing slang and emojis | Text cleaning and normalization |
| Real-time prediction delays | Efficient DistilBERT model |
| Flask integration | Backend routing |
| Identifying harmful content | Model-based classification |
| Temporary restrictions | Python datetime functions |
| Incorrect moderation decisions | Model evaluation and improved classification |

---

## 13. Future Enhancements

The following improvements are planned:

1. **Multilingual Support:** Detect harmful content in Hindi, Marathi, and other languages.
2. **Advanced Model Integration:** Explore larger transformer models.
3. **User Management:** Implement authentication and violation history.
4. **Mobile Application:** Develop Android and iOS applications.
5. **Cloud Deployment:** Improve scalability and accessibility.
6. **Improved Moderation:** Introduce human review and appeal mechanisms.

---

## 14. Team Contributions

| Team Member | Contribution |
|-------------|--------------|
| Pavan Dolle | DistilBERT Model Development and Training |
| Atharva Gadekar | Flask Web Interface Implementation |
| Sunny Gend | Restriction System Development |
| Om Gojamgunde | Testing, Validation, and Documentation |

**Project Guide:** Mrs. Apurva Pilay

**Institution:** JSPM University, Pune

**Department:** Computer Science and Engineering

---

## 15. Conclusion

This project demonstrates the application of Natural Language Processing and transformer-based deep learning to cyberbullying and hate speech detection.

By combining DistilBERT with a Flask web application, the system provides multiclass text classification and supports automated content moderation.

The project highlights practical applications of machine learning, deep learning, NLP, and web development in addressing online safety challenges.

---

## License

A license has not yet been specified for this project. Any future redistribution of the dataset or trained model should comply with the applicable licenses and permissions.
