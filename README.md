<h1>
  <picture>
    <source media="(prefers-reduced-motion: reduce)" srcset="assets/hero/hero-static.svg">
    <img src="assets/hero/hero.svg" width="1000" alt="Idriss Lemnouni — AI and Data Science, Computer Vision, Geospatial Intelligence">
  </picture>
</h1>

I'm a final-year agricultural engineering student at IAV Hassan II in Rabat, Morocco, specializing in applied data science. I build machine learning and computer vision benchmarks, process satellite imagery, and turn data and models into reproducible pipelines and local tools. My agronomy training shapes how I choose evaluation splits, interpret field and satellite data, and decide what a result can support.

[Selected work](#selected-work) · [All repositories](https://github.com/idriss-lemnouni?tab=repositories) · [LinkedIn](https://ma.linkedin.com/in/idrisslemnouni)

## Technical Expertise

- **Programming and analysis** · Python, R, SQL, Jupyter, pandas, NumPy, Matplotlib
- **Machine learning and vision** · PyTorch, scikit-learn, XGBoost, CNNs, transfer learning, calibration, time-series backtesting
- **Earth observation and GIS** · Sentinel-2, Rasterio/GDAL, spectral indices, QGIS, PostGIS, Leaflet
- **Data engineering** · PySpark, Spark SQL, Parquet, HDFS, Airflow, Kafka, SQLite
- **Research software and MLOps** · FastAPI, MLflow, Docker Compose, Quarto, Git and GitHub Actions

## Selected Work

<table>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/idriss-lemnouni/plant-disease-detection/blob/f249834b8869335597fd6e9cbc59b1167715df6a/reports/figures/confusion-matrix.png"><img src="assets/projects/bean-leaf-benchmark.webp" width="100%" alt="Confusion matrix for MobileNet on the three bean-leaf classes"></a>
<h3><a href="https://github.com/idriss-lemnouni/plant-disease-detection">Plant Disease Detection</a></h3>
<p>Compared a compact CNN with MobileNetV3 transfer learning and calibrated probabilities on annotated Ugandan bean-leaf photos.</p>
<p><strong>0.8775 macro-F1 vs. 0.6365</strong> for the compact CNN on the supplied 128-image test split. External farms were outside the evaluation.</p>
<p><sub>PyTorch · MobileNetV3 · Grad-CAM · FastAPI</sub><br><a href="https://github.com/idriss-lemnouni/plant-disease-detection/blob/f249834b8869335597fd6e9cbc59b1167715df6a/reports/metrics.json">Evaluation results</a></p>
</td>
<td width="50%" valign="top">
<a href="https://github.com/idriss-lemnouni/satellite-crop-monitoring/blob/b622b0f1de61bab12ed5edbf08dd9d4ca4aa753f/reports/figures/ndvi-maps.png"><img src="assets/projects/sentinel-seasonal-maps.webp" width="100%" alt="NDVI maps for seven Sentinel-2 dates over the same Iowa landscape"></a>
<h3><a href="https://github.com/idriss-lemnouni/satellite-crop-monitoring">Satellite Crop Monitoring</a></h3>
<p>Aligned seven Sentinel-2 scenes on a 20 m grid and compared vegetation and water indices across the Iowa growing season.</p>
<p><strong>99.61% shared valid coverage</strong> across the study window after masking. The indices describe seasonal patterns at landscape scale.</p>
<p><sub>Sentinel-2 · Rasterio/GDAL · NumPy · GeoTIFF</sub><br><a href="https://github.com/idriss-lemnouni/satellite-crop-monitoring/blob/b622b0f1de61bab12ed5edbf08dd9d4ca4aa753f/reports/scene-quality.json">Coverage audit</a></p>
</td>
</tr>
</table>

<table>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/idriss-lemnouni/crop-yield-prediction/blob/6a59330c7743f68c27b239e70d774d62f4f1d099/reports/figures/model-comparison.png"><img src="assets/projects/county-yield-benchmark.webp" width="100%" alt="Validation and final-test RMSE for four county maize-yield models"></a>
<h3><a href="https://github.com/idriss-lemnouni/crop-yield-prediction">Crop Yield Prediction</a></h3>
<p>Benchmarked US county maize forecasts using weather and soil against historical baselines. On 2016–2018 data, XGBoost reached <strong>33.21 bu/acre RMSE</strong> versus 26.79 for the county trend.</p>
<p><sub>XGBoost · scikit-learn · SHAP</sub><br><a href="https://github.com/idriss-lemnouni/crop-yield-prediction/blob/6a59330c7743f68c27b239e70d774d62f4f1d099/reports/metrics.json">Evaluation results</a></p>
</td>
<td width="50%" valign="top">
<a href="https://github.com/idriss-lemnouni/nyc-trip-record-lakehouse/blob/686aa62b4c1635f149b0d0e2cfe9ab5ddb67b99f/figures/results/partition-pruning.png"><img src="assets/projects/spark-partition-pruning.webp" width="100%" alt="Candidate Parquet files and local query timings for flat and day-partitioned layouts"></a>
<h3><a href="https://github.com/idriss-lemnouni/nyc-trip-record-lakehouse">NYC Trip Record Lakehouse</a></h3>
<p>Built a Spark backfill for two official taxi snapshots with schema reconciliation and quality checks. Day partitioning cut candidate Parquet size <strong>from 112.44 MB to 1.85 MB</strong> for one tested query with identical aggregates.</p>
<p><sub>PySpark · Spark SQL · HDFS · Airflow</sub><br><a href="https://github.com/idriss-lemnouni/nyc-trip-record-lakehouse/blob/686aa62b4c1635f149b0d0e2cfe9ab5ddb67b99f/reports/spark-metrics.json">Local benchmark</a></p>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/idriss-lemnouni/broadbalk-longitudinal-trial-analysis/blob/bc666e7798f8804873a228ec0d44e03205ca494f/figures/results/grain-trajectories.png"><img src="assets/projects/broadbalk-grain-trajectories.webp" width="100%" alt="Historical grain yield trajectories for three fixed Broadbalk strips"></a>
<h3><a href="https://github.com/idriss-lemnouni/broadbalk-longitudinal-trial-analysis">Broadbalk Wheat Trial</a></h3>
<p>Reanalysed grain and straw yields across 74 historical seasons. GLS with AR(1) errors made little difference to OLS forecast error on the held-out 1915–1925 seasons.</p>
<p><sub>R · nlme · Quarto</sub><br><a href="https://github.com/idriss-lemnouni/broadbalk-longitudinal-trial-analysis/blob/bc666e7798f8804873a228ec0d44e03205ca494f/reports/scores.csv">Held-out scores</a></p>
</td>
<td width="50%" valign="top">
<a href="https://github.com/idriss-lemnouni/agri-ml-platform/blob/54dfbec6cbdf6e46359523d34e6fa34bad979e46/reports/figures/permutation-importance.png"><img src="assets/projects/agri-ml-feature-importance.webp" width="100%" alt="Permutation importance for weather and shallow soil-moisture inputs"></a>
<h3><a href="https://github.com/idriss-lemnouni/agri-ml-platform">Agri ML Release &amp; Monitoring</a></h3>
<p>Packaged a shallow soil-moisture screening model with experiment tracking, a checksum-bound release and a local API. Replayed <strong>40 historical requests</strong> to exercise telemetry and input-shift diagnostics.</p>
<p><sub>FastAPI · MLflow · SQLite · Docker</sub><br><a href="https://github.com/idriss-lemnouni/agri-ml-platform/blob/54dfbec6cbdf6e46359523d34e6fa34bad979e46/reports/replay-monitoring.json">Local replay report</a></p>
</td>
</tr>
</table>

## More Projects

- **AI & computer vision** · [Orchard fruit counting](https://github.com/idriss-lemnouni/orchard-fruit-counting-robustness), [crop parcel segmentation](https://github.com/idriss-lemnouni/parcel-crop-segmentation)
- **Agricultural intelligence** · [Soil-moisture forecasting](https://github.com/idriss-lemnouni/agriculture-time-series), [crop water demand](https://github.com/idriss-lemnouni/crop-water-demand)
- **Geospatial & Earth observation** · [WaPOR water productivity atlas](https://github.com/idriss-lemnouni/wapor-water-productivity-atlas), [Sentinel cloud-mask transfer](https://github.com/idriss-lemnouni/sentinel-cloud-mask-transfer-audit)
- **Data engineering** · [Agricultural data quality](https://github.com/idriss-lemnouni/agri-data-quality), [river gauge event replay](https://github.com/idriss-lemnouni/river-gauge-event-replay)
- **Scientific research** · [Soil carbon spatial transfer](https://github.com/idriss-lemnouni/soil-carbon-spatial-transfer), [stream nutrients survey inference](https://github.com/idriss-lemnouni/stream-nutrients-survey-inference)
- **Applied analytics** · [Scientific evidence retrieval](https://github.com/idriss-lemnouni/scientific-evidence-retrieval-audit), [temporal transaction risk](https://github.com/idriss-lemnouni/temporal-transaction-risk-benchmark)

## How I Work

- **Data integrity** · Record provenance and report gaps before joining or modelling.
- **Reproducibility** · Pin inputs and keep scripts, tests and results together.
- **Evaluation** · Hold out time periods or locations where appropriate and compare against simple baselines.
- **Engineering** · Package useful workflows behind validated interfaces and exercise them with real inputs.

## Background

**Institut Agronomique et Vétérinaire Hassan II**, Rabat, Morocco · Final-year Agricultural Engineering student, Applied Data Science. Coursework and projects span statistical learning, deep learning, geospatial analysis, agricultural systems and data engineering.

French · DELF B2 / English · C1 (self-assessed)

## Let's Connect

[GitHub profile and contribution activity](https://github.com/idriss-lemnouni) · [LinkedIn](https://ma.linkedin.com/in/idrisslemnouni)
