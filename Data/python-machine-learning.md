# Python for Machine Learning

Most applied machine learning work is orchestrated in Python. Training kernels run in C++, CUDA, or similar. Python defines the data pipeline, the model, the metrics, and the experiment record.

## Libraries by job

| Job | Common libraries |
| --- | --- |
| Classic models on tables | scikit-learn, XGBoost, LightGBM |
| Deep learning | PyTorch, and sometimes TensorFlow or JAX |
| Transformers and NLP | Hugging Face `transformers`, `tokenizers`, `datasets` |
| Experiment tracking | MLflow, Weights & Biases, or plain files |
| Feature storage and serving | Feast, or a warehouse plus an application database |
| Model serving | FastAPI, TorchServe, BentoML, or a cloud endpoint |

scikit-learn's `Pipeline` and `ColumnTransformer` keep preprocessing attached to the model so training and inference apply the same steps. Fit transformers on training data only. Fitting on the full dataset leaks test information into the model.

## A supervised workflow

1. Define the decision the model supports and the label that represents it.
2. Split data by time or by entity when rows are not independent. A random split overstates accuracy on time series and on repeated users.
3. Establish a simple baseline (majority class, previous value, linear model) before a complex model.
4. Train, then report the metric that matches the cost of errors. Accuracy is a poor summary on rare events. Use precision, recall, PR-AUC, or a domain cost.
5. Inspect errors, calibration, and slices (region, device, cohort), not only the headline score.
6. Save the fitted pipeline, the data version, the code version, and the metric. An unversioned `model.pkl` cannot be audited.

```python
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression

model = Pipeline([
    ("scale", StandardScaler()),
    ("clf", LogisticRegression(max_iter=1000)),
])
model.fit(X_train, y_train)
```

## Deep learning notes

PyTorch models are classes whose `forward` method defines the computation graph. Data loaders batch tensors. Move tensors and parameters to the same device. Training loops should record loss, a validation metric, and a checkpoint of the best weights.

GPU memory, batch size, and data loading often dominate wall time. Preprocess once and store tensors or Arrow tables. Keep augmentation in the loader when it must be random per epoch.

## Shipping

A notebook score is not a deployment. Export a single inference function that accepts raw input, validates it, applies the saved preprocessing, and returns a prediction plus enough metadata to log. Monitor input drift and outcome drift after release. Retrain on a schedule or when the metric drops, and keep the previous model so you can roll back.

Python is also the usual language for evaluation harnesses, prompt tests, and retrieval-augmented generation pipelines, where the "model" is an external API and the local code owns chunking, search, and citation checks.
