# Gender Detection System

A Machine Learning-based web application that predicts the gender of a person based on a person's name. The system uses a trained classification model and is deployed using Flask to provide real-time predictions through a simple web interface.

## Features

- Predicts gender from a given name
- Machine Learning classification model
- Real-time prediction using Flask
- User-friendly web interface
- Fast and lightweight application

## Technologies Used

- Python
- Flask
- Scikit-learn
- Pandas
- NumPy
- HTML
- CSS
- Pickle

## Project Structure

```
Gender-Detection-System/
│
├── app.py
├── train_model.py
├── gender_model.pkl
├── vectorizer.pkl
├── requirements.txt
│
├── templates/
│   └── index.html
│
├── static/
│   └── style.css
│
├── dataset/
│   └── gender.csv
│
└── README.md
```

## Dataset

The model is trained on a dataset containing names and their corresponding genders.

Example:

| Name  | Gender |
|--------|---------|
| Rahul | Male |
| Priya | Female |
| David | Male |
| Sneha | Female |

## Installation

### Clone the Repository

```bash
git clone https://github.com/Ashashaik14/Gender-Detection-System.git
```

### Navigate to the Project Folder

```bash
cd Gender-Detection-System
```

### Install Required Packages

```bash
pip install -r requirements.txt
```

### Run the Flask Application

```bash
python app.py
```

### Open in Browser

```text
http://127.0.0.1:5000
```

## Usage

1. Enter a name in the input field.
2. Click the **Predict Gender** button.
3. View the predicted gender instantly.

## Model Information

- Algorithm: Random Forest Classifier
- Feature Extraction: TF-IDF Vectorization
- Classification Type: Supervised Learning
- Expected Accuracy: 85%–90%

## Sample Output

Input:

```
Asha
```

Output:

```
Predicted Gender: Female
```

## Future Enhancements

- Improve model accuracy using larger datasets
- Deploy the application on cloud platforms
- Add confidence score for predictions
- Support multilingual name datasets
- Enhance UI design and user experience

## Author

**Asha Shaik**

GitHub: https://github.com/Ashashaik14

## License

This project is licensed under the MIT License.