# Fitness Activity Clustering with K-Means

This mini-project uses K-Means to group daily activity records into a few broad patterns. The two features used are average daily steps and active minutes per day.

## Dataset

The file `fitness_activity_data.csv` contains **225 synthetic records** created for this project. It is not real Fitbit data and does not describe actual people.

| Column | Description | Used for clustering? |
| --- | --- | --- |
| `participant_id` | Row identifier | No |
| `avg_daily_steps` | Average steps in a day | Yes |
| `active_minutes_per_day` | Active minutes in a day | Yes |

The two features measure different activity behaviours. Neither is calculated directly from the other. The ID column is excluded because it has no activity meaning.

## What the notebook does

1. Loads the CSV and checks the data.
2. Plots steps against active minutes.
3. Scales the two features with `MinMaxScaler`.
4. Runs the Elbow Method for k = 1 to 10 and plots inertia (SSE).
5. Chooses k = 3 based on the bend in the elbow plot.
6. Fits K-Means with `fit_predict()` and adds a `cluster` column.
7. Plots the clusters with their centroids and a legend.
8. Describes the three groups using their average values.
9. Compares the result with the silhouette score (optional part).

## Result

For this dataset, the three groups have the following averages:

| Activity profile | Average daily steps | Average active minutes | Records |
| --- | ---: | ---: | ---: |
| Lower activity | 2,611 | 16.8 | 62 |
| Moderate activity | 7,829 | 58.4 | 110 |
| Higher activity | 13,325 | 109.4 | 53 |

The silhouette score for k = 3 is **0.598**. It is the highest score among the tested values from 2 to 10. The cluster numbers assigned by K-Means are arbitrary, so the profile names are based on the average step count rather than the number itself.

## Plots

### Elbow Method

![Elbow plot](images/elbow_method.png)

### Final clusters

![Activity clusters](images/activity_clusters.png)

## Run the notebook

Keep the notebook and CSV in the same folder.

```bash
pip install -r requirements.txt
jupyter notebook
```

Then open `fitness_activity_kmeans.ipynb` and run the cells from top to bottom.

The notebook is also compatible with Google Colab. Upload the CSV to the Colab session before running the data-loading cell.

## Files

```text
fitness-activity-kmeans/
├── fitness_activity_kmeans.ipynb
├── fitness_activity_data.csv
├── README.md
├── requirements.txt
├── .gitignore
├── generate_dataset.py
└── images/
    ├── elbow_method.png
    └── activity_clusters.png
```

## Reproducibility

Run `python generate_dataset.py` to recreate the CSV. The script uses NumPy's random seed set to `42`. The K-Means runs use `random_state=42` and `n_init=10` so the results can be reproduced with the same data and compatible library versions.

## Limitations

This is a small synthetic dataset created to demonstrate K-Means. It is not representative of a real population and should not be used to make health or fitness decisions. K-Means also requires the number of clusters to be selected in advance, and different data can lead to a different value of k.
