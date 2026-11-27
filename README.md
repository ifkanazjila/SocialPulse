\# SocialPulse — Indonesian Social Media Sentiment Analysis



<p align="center">

&#x20; <strong>Turning Indonesian Text into Meaningful Insights.</strong>

</p>



<p align="center">

&#x20; <img src="https://img.shields.io/badge/Python-3.12-blue?logo=python" />

&#x20; <img src="https://img.shields.io/badge/Streamlit-App-FF4B4B?logo=streamlit\&logoColor=white" />

&#x20; <img src="https://img.shields.io/badge/Scikit--learn-Machine%20Learning-orange?logo=scikitlearn" />

&#x20; <img src="https://img.shields.io/badge/Status-Completed-success" />

</p>



\## Overview



\*\*SocialPulse\*\* is a machine learning-based web application designed to analyze sentiment in Indonesian text. It classifies text into three sentiment categories: \*\*Positive, Negative, and Neutral\*\*.



Built using Natural Language Processing (NLP) techniques and a Linear Support Vector Machine (SVM) classifier, SocialPulse provides an interactive platform for understanding public opinions and extracting sentiment insights from textual data.



The application is developed with Streamlit, allowing users to perform sentiment analysis through a simple and intuitive interface.



\## Features



\- \*\*Dashboard\*\* — Provides an overview of the application and its machine learning model.

\- \*\*Single Text Prediction\*\* — Analyzes individual Indonesian text and predicts its sentiment.

\- \*\*Batch Prediction\*\* — Uploads a CSV file to analyze multiple text entries at once.

\- \*\*Sentiment Analytics\*\* — Visualizes sentiment distribution and summarizes prediction results.

\- \*\*Download Results\*\* — Exports batch prediction results for further analysis.



\## Machine Learning Workflow



SocialPulse follows a machine learning workflow consisting of:



1\. \*\*Data Preparation\*\* — Preparing and splitting the dataset into training, validation, and testing sets.

2\. \*\*Text Preprocessing\*\* — Cleaning text by removing URLs, mentions, hashtags, numbers, punctuation, and unnecessary whitespace.

3\. \*\*Feature Extraction\*\* — Converting text into numerical features using TF-IDF.

4\. \*\*Model Training\*\* — Training a Linear Support Vector Machine (SVM) classifier.

5\. \*\*Hyperparameter Tuning\*\* — Using Grid Search to find the best model configuration.

6\. \*\*Model Evaluation\*\* — Evaluating model performance using Accuracy, Precision, Recall, and F1-Score.

7\. \*\*Deployment Interface\*\* — Integrating the trained model into an interactive Streamlit application.



\## Dataset



This project uses the \*\*SmSA (Sentiment Analysis) dataset\*\* from IndoNLU.



The dataset contains Indonesian text labeled with sentiment categories.



| Dataset Split | Number of Samples |

|---|---:|

| Training | 10,933 |

| Validation | 1,246 |

| Testing | 500 |



\## Model \& Performance



The selected model combines TF-IDF feature extraction with a Linear SVM classifier.



\*\*Best Hyperparameters:\*\*



| Parameter | Value |

|---|---|

| Classifier | Linear SVM |

| C | 0.5 |

| Class Weight | balanced |

| TF-IDF Max Features | 10,000 |

| N-gram Range | (1, 2) |



\*\*Model Evaluation Results:\*\*



| Metric | Score |

|---|---:|

| Accuracy | 79.80% |

| Macro F1-Score | 75.18% |



\*\*Classification Report:\*\*



| Sentiment | Precision | Recall | F1-Score |

|---|---:|---:|---:|

| Negative | 0.7490 | 0.9657 | 0.8437 |

| Neutral | 0.7097 | 0.5000 | 0.5867 |

| Positive | 0.9029 | 0.7596 | 0.8251 |



The model achieves an accuracy of 79.80% on the test set. However, neutral sentiment remains more challenging to classify, indicating an opportunity for further model improvement.



\## Tech Stack



\- \*\*Programming Language:\*\* Python

\- \*\*Data Processing:\*\* Pandas, NumPy

\- \*\*Machine Learning:\*\* Scikit-learn

\- \*\*NLP:\*\* TF-IDF Vectorization

\- \*\*Model:\*\* Linear Support Vector Machine (SVM)

\- \*\*Visualization:\*\* Matplotlib

\- \*\*Web Application:\*\* Streamlit

\- \*\*Model Serialization:\*\* Joblib

\- \*\*Development Environment:\*\* Google Colab, Visual Studio Code



\## Project Structure



```text

SocialPulse/

│

├── models/

│   ├── socialpulse\_model.pkl

│   └── model\_info.json

│

├── app.py

├── SocialPulse.ipynb

├── test\_model.py

├── .gitignore

└── README.md

```



\## Installation \& Usage



Follow these steps to run SocialPulse locally.



\### 1. Clone the Repository



```bash

git clone https://github.com/ifkanazjila/SocialPulse.git

cd SocialPulse

```



\### 2. Create a Virtual Environment



```bash

python -m venv .venv

```



Activate the environment:



\*\*Windows:\*\*

```bash

.venv\\Scripts\\activate

```



\*\*macOS / Linux:\*\*

```bash

source .venv/bin/activate

```



\### 3. Install Dependencies



```bash

pip install streamlit pandas scikit-learn==1.6.1 joblib==1.6.0 matplotlib

```



\### 4. Run the Application



```bash

python -m streamlit run app.py

```



The application will be available at:



```text

http://localhost:8501

```



\## Future Improvements



\- Improve neutral sentiment classification.

\- Experiment with more advanced Indonesian NLP models.

\- Expand the dataset to cover more diverse social media topics.

\- Add more detailed sentiment insights and visualizations.

\- Deploy the application to a public cloud platform.



\## Author



\*\*Ifka Rosmalita Nur Nazjila\*\*



Informatics Engineering Student  

Universitas Brawijaya



GitHub: \[@ifkanazjila](https://github.com/ifkanazjila)



\---



<p align="center">

&#x20; <i>SocialPulse — Turning Opinions into Insights.</i>

</p>

