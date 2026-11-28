\# 🚲 Bike Rental Prediction



\## 1. Project Overview



The Bike Rental Prediction project focuses on predicting the daily demand for bike rentals using Machine Learning. It uses historical rental data along with weather conditions and calendar information to estimate how many bikes may be rented on a particular day.



\## 2. Problem Statement



The main objective of this project is to build a Machine Learning model that can accurately estimate daily bike rental demand based on factors such as temperature, humidity, wind speed, weather conditions, and date-related information.



This prediction can help bike rental businesses understand customer demand and plan their resources more effectively.



\## 3. Technologies Used



The following tools and libraries were used to develop this project:



\- \*\*Python\*\* – For programming and model development.

\- \*\*Pandas\*\* – For data cleaning and data manipulation.

\- \*\*NumPy\*\* – For numerical calculations.

\- \*\*Matplotlib and Seaborn\*\* – For data visualization and exploratory data analysis.

\- \*\*Scikit-learn\*\* – For data preprocessing, model training, and evaluation.

\- \*\*Streamlit\*\* – For building the interactive web application.

\- \*\*Joblib\*\* – For saving and loading the trained Machine Learning model.

\- \*\*Jupyter Notebook\*\* – For performing data analysis and model development.



\## 4. Machine Learning Model



After exploring the dataset and experimenting with different Machine Learning algorithms, the Gradient Boosting Regressor was selected as the final model.



The following techniques were used during model development:



\- Data preprocessing using StandardScaler and OneHotEncoder.

\- Training and evaluation of multiple regression models.

\- Hyperparameter tuning using GridSearchCV.

\- Model evaluation using MAE, RMSE, and R² Score.

\- Saving the final trained model for future predictions.



\## 5. Model Performance



The final Gradient Boosting model achieved the following results on the test dataset:



| Evaluation Metric | Result |

|---|---:|

| MAE | 774.41 |

| RMSE | 923.22 |

| R² Score | 0.7575 |



These results indicate that the model explains approximately 75.75% of the variation in bike rental demand on the test dataset.



\## 6. Application Features



An interactive web application was developed using Streamlit. It allows users to enter different inputs and obtain estimated daily bike rental demand.



The application includes:



\- Date selection for the prediction.

\- Automatic calculation of calendar-related features.

\- Holiday and working-day information.

\- Weather condition selection.

\- Temperature, humidity, and wind speed inputs.

\- Instant bike rental predictions.

\- An option to view the input data provided to the model.



\## 7. Installation



First, make sure Python is installed on your system.



Download or clone this project and open its folder in Command Prompt or a terminal.



Install all the required libraries using:



```bash

pip install -r requirements.txt

```



\## 8. Run the Application



After installing the dependencies, start the Streamlit application using:



```bash

streamlit run app.py

```



The application will open in your web browser, where you can enter the required information and generate predictions.



\## 9. Trained Model



The final trained Machine Learning model is saved as:



`final\_bike\_rental\_model.pkl`



This file contains the trained model and preprocessing pipeline required to make predictions without training the model again.



\## 10. Important Limitation



The model was trained using historical bike rental data from 2011–2012. Therefore, the current application supports predictions only for dates within this period.



Predictions for dates outside the training period are not supported by the current version of the application.



\## 11. Conclusion



Through this project, I explored the complete Machine Learning workflow, starting from data analysis and preprocessing to model training, evaluation, and deployment.



The final model uses historical rental patterns, weather conditions, and calendar information to estimate daily bike rental demand.



This project also demonstrates how Machine Learning models can be integrated into an interactive web application using Streamlit, making predictions easier for users to access and understand.

## 12. Live Application

The Bike Rental Prediction application is deployed using Streamlit Community Cloud.

**Try the live application here:**

[🚲 Bike Rental Prediction – Live Demo](https://bike-rental-prediction-aditya.streamlit.app/)

## Project Screenshot

## Project Screenshot

[View Bike Rental Prediction Screenshot (PDF)](./Bike%20Rental%20Prediction%20%C2%B7%20Streamlit.pdf)
