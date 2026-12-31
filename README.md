# Fitness Activity Clustering using K-Means

## About the Project

This project applies the K-Means clustering algorithm to group daily fitness activity records based on their activity patterns.

The objective is to identify groups of individuals with similar activity levels using two features: average daily steps and active minutes per day.

K-Means is an unsupervised machine learning algorithm, which means it groups data based on similarities without requiring predefined labels.

## Dataset

The dataset used in this project is `fitness_activity_data.csv`, containing 225 synthetic records created using Python.

Each record contains the following columns:

| Column | Description |
|---|---|
| `participant_id` | Unique identifier for each record |
| `avg_daily_steps` | Average number of steps taken per day |
| `active_minutes_per_day` | Number of active minutes per day |

The model uses only `avg_daily_steps` and `active_minutes_per_day` for clustering. The participant ID is excluded because it does not represent an activity measurement.

**Note:** The dataset is synthetic and was created for this mini-project. It does not contain real personal or health data.

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Scikit-learn
- Jupyter Notebook

## Methodology

The project follows these steps:

**1. Data Loading and Exploration**

The CSV file is loaded using Pandas. The dataset is examined to understand its dimensions, column types, summary statistics and missing values.

**2. Initial Data Visualisation**

A scatter plot is created using average daily steps and active minutes to observe how the records are distributed.

**3. Feature Scaling**

`MinMaxScaler` is used to scale both numerical features to a common range between 0 and 1. This is important because the features have different numerical ranges.

**4. Elbow Method**

K-Means is run for values of k ranging from 1 to 10. The inertia (sum of squared errors or SSE) is recorded for each value and plotted to identify a suitable number of clusters.

**5. Selecting the Number of Clusters**

After examining the Elbow plot, k = 3 is selected because the curve begins to flatten around this point, indicating smaller improvements from adding more clusters.

**6. Building the Final Model**

The final K-Means model is trained using `fit_predict()`. The predicted cluster labels are added to the original DataFrame as a new column named `cluster`.

**7. Cluster Visualisation**

The resulting clusters are plotted using different colours. The cluster centroids are also marked on the graph, with a legend to distinguish them.

**8. Cluster Interpretation**

The average steps and active minutes of each cluster are calculated to understand the activity patterns represented by the groups.

**9. Model Evaluation**

The silhouette score is calculated to compare the quality of clustering for different values of k.

## Elbow Method

The Elbow Method helps determine a suitable number of clusters by examining how the inertia changes as k increases.

In this project, the curve begins to flatten around k = 3. Therefore, three clusters are selected for the final model.

![Elbow Method](elbow_method.png)

## Clustering Results

The final model identifies three broad activity groups.

| Activity Group | Average Daily Steps | Average Active Minutes | Number of Records |
|---|---:|---:|---:|
| Lower Activity | 2,611 | 16.8 | 62 |
| Moderate Activity | 7,829 | 58.4 | 110 |
| Higher Activity | 13,325 | 109.4 | 53 |

The groups can be interpreted as follows:

- **Lower Activity:** Records with comparatively fewer daily steps and active minutes.
- **Moderate Activity:** Records with activity levels between the lower and higher groups.
- **Higher Activity:** Records with comparatively more daily steps and active minutes.

The cluster numbers assigned by K-Means are arbitrary. These descriptions are based on the average feature values of each group.

## Final Cluster Visualisation

The scatter plot below shows the three clusters in different colours. The black star markers represent the cluster centroids.

![K-Means Activity Clusters](activity_clusters.png)

## Model Evaluation

The silhouette score is used as an additional measure to evaluate how well the data points fit within their assigned clusters.

For the selected model with k = 3, the silhouette score is **0.598**.

Among the tested values from k = 2 to k = 10, k = 3 produced the highest silhouette score for this dataset.

This supports the choice of three clusters based on the Elbow Method.

## How to Run the Project

Follow these steps to run the notebook on your local machine.

**1. Clone the repository**

```bash
git clone https://github.com/shaurya13336/fitness-activity-kmeans.git
```

**2. Open the project directory**

```bash
cd fitness-activity-kmeans
```

**3. Install the required libraries**

```bash
pip install -r requirements.txt
```

**4. Start Jupyter Notebook**

```bash
jupyter notebook
```

Open `fitness_activity_kmeans.ipynb` and run the cells in order.

Make sure that `fitness_activity_data.csv` is kept in the same directory as the notebook.

To generate the dataset again, run:

```bash
python generate_dataset.py
```

## Project Structure

```text
fitness-activity-kmeans/
│
├── README.md
├── activity_clusters.png
├── elbow_method.png
├── fitness_activity_data.csv
├── fitness_activity_kmeans.ipynb
├── generate_dataset.py
└── requirements.txt
```

## Reproducibility

A fixed random seed (`42`) is used while generating the dataset. The K-Means models also use `random_state=42` and `n_init=10` to make the results reproducible.

Running the dataset generation script recreates the CSV file used by the notebook.

## Limitations

This project uses a small synthetic dataset created for experimentation and learning. The results may differ when using real-world fitness data.

Only two features are considered for clustering, so other factors that may influence physical activity are not included.

The identified groups should be understood as patterns within this sample and not as medical or fitness recommendations.

## Conclusion

This project demonstrates the use of K-Means clustering for identifying patterns in an unlabelled dataset.

By applying feature scaling, the Elbow Method and silhouette score evaluation, three broad activity groups were identified based on average daily steps and active minutes.

The project provided practical experience with data preprocessing, unsupervised machine learning, model evaluation and data visualisation using Python.
