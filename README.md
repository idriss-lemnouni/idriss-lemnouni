<img src="assets/header/header.svg" width="100%" alt="Idriss Lemnouni, agricultural engineering student and applied data scientist. ASCII portrait in a satellite-style reticle marked with the coordinates of Rabat, with public repositories, contributions over the last twelve months, 48.2 million records in the AgriData Haouz lake and 5,448 variograms fitted by Spark.">

<p align="center">✦ ─────────────────────────────── ✦</p>

## From field to model

I'm a final-year agricultural engineering student at IAV Hassan II in Rabat, specializing in applied data science. I build data pipelines and models for crops, water and land: streaming sensor data through Kafka and Spark, processing Sentinel-2 and MODIS imagery, training and auditing computer vision and forecasting models, and mapping the results. My agronomy training decides how I split data, which baseline a model must beat, and what a result can support.

[Flagship project](#flagship--agridata-haouz) · [Selected work](#selected-work) · [Background](#background) · [Activity](#momentum) · [LinkedIn](https://www.linkedin.com/in/idrisslemnouni) · [Email](mailto:idrisslemnouni@gmail.com)

<p align="center">✦ ─────────────────────────────── ✦</p>

## Flagship · AgriData Haouz

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/flagship/architecture-dark.svg">
  <img src="assets/flagship/architecture-light.svg" width="100%" alt="AgriData Haouz architecture: simulated sensors stream through Kafka and Spark Structured Streaming into Cassandra, Valkey and TimescaleDB; satellite and reanalysis batches land in HDFS and are processed by Spark into TimescaleDB, Qdrant and HDFS gold; a Flask API serves the observatory pages.">
</picture>

A data platform for 100 agricultural parcels across Al Haouz province, Morocco. Simulated field sensors stream through a three-broker Kafka cluster into Spark Structured Streaming. Eight years of MODIS and VIIRS surface temperature, Sentinel-2 NDVI and ERA5-Land weather feed an HDFS lake, where Spark fits the geostatistical models for every month. A Flask and Leaflet observatory serves live readings, satellite series, similar-parcel search and monthly kriged maps.

<table>
<tr>
<td width="56%" valign="top"><a href="https://github.com/idriss-lemnouni/AgriData-Haouz#screenshots"><img src="assets/flagship/observatory-kriged-maps.webp" width="100%" alt="AgriData Haouz observatory: map of Al Haouz with kriged October 2026 temperature, parcel markers and the ranked table of twelve kriging variants"></a></td>
<td width="44%" valign="top">

**Measured on one laptop, 10 December 2026**

- **48.2 M** records ingested, above the 30 M target
- **0 lost, 0 duplicated** of 180,000 messages with a Kafka broker stopped mid-production
- **5,448** variogram models fitted by Spark in 15 minutes
- **40×** faster queries on partitioned Parquet than on raw CSV
- **102 of 102** HTTP acceptance checks on 29 routes

<sub>Kafka · Spark · HDFS · Cassandra · TimescaleDB · PostGIS · Valkey · Qdrant · Flask · Leaflet · Docker Compose</sub>

[Repository](https://github.com/idriss-lemnouni/AgriData-Haouz) · [Results and evidence](https://github.com/idriss-lemnouni/AgriData-Haouz#measured-results)

</td>
</tr>
</table>

<p align="center">✦ ─────────────────────────────── ✦</p>

## Selected work

<table>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/idriss-lemnouni/plant-disease-detection"><img src="assets/projects/bean-leaf-benchmark.webp" width="100%" alt="Confusion matrix for MobileNet on the three bean-leaf classes"></a>
<h3><a href="https://github.com/idriss-lemnouni/plant-disease-detection">Plant Disease Detection</a></h3>
<p>Compared a compact CNN with MobileNetV3 transfer learning and calibrated probabilities on annotated Ugandan bean-leaf photos.</p>
<p><strong>0.8775 macro-F1 vs. 0.6365</strong> for the compact CNN on the supplied 128-image test split. External farms were outside the evaluation.</p>
<p><sub>PyTorch · MobileNetV3 · Grad-CAM · FastAPI</sub><br><a href="https://github.com/idriss-lemnouni/plant-disease-detection/blob/f249834b8869335597fd6e9cbc59b1167715df6a/reports/metrics.json">Evaluation results</a></p>
</td>
<td width="50%" valign="top">
<a href="https://github.com/idriss-lemnouni/satellite-crop-monitoring"><img src="assets/projects/sentinel-seasonal-maps.webp" width="100%" alt="NDVI maps for seven Sentinel-2 dates over the same Iowa landscape"></a>
<h3><a href="https://github.com/idriss-lemnouni/satellite-crop-monitoring">Satellite Crop Monitoring</a></h3>
<p>Aligned seven Sentinel-2 scenes on a 20 m grid and compared vegetation and water indices across the Iowa growing season.</p>
<p><strong>99.61% shared valid coverage</strong> across the study window after masking. The indices describe seasonal patterns at landscape scale.</p>
<p><sub>Sentinel-2 · Rasterio/GDAL · NumPy · GeoTIFF</sub><br><a href="https://github.com/idriss-lemnouni/satellite-crop-monitoring/blob/b622b0f1de61bab12ed5edbf08dd9d4ca4aa753f/reports/scene-quality.json">Coverage audit</a></p>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/idriss-lemnouni/portfolio-drought-monitoring"><img src="assets/projects/tadla-drought-indices.webp" width="100%" alt="NDVI, NDMI and SAVI maps of the Tadla pilot grid at the date of the lowest NDMI anomaly"></a>
<h3><a href="https://github.com/idriss-lemnouni/portfolio-drought-monitoring">Drought Monitoring, Tadla Plain</a></h3>
<p>Mapped NDVI, NDMI and SAVI anomalies on 11,265 cropland cells in Morocco from 20 Sentinel-2 scenes, February to May, 2021–2025.</p>
<p>A same-month reference <strong>cut NDMI error by 12.3%</strong> on held-out 2025 data, while NDVI gained nothing. No causal rainfall effect is claimed.</p>
<p><sub>Sentinel-2 · Rasterio · ESA WorldCover · Streamlit</sub><br><a href="https://github.com/idriss-lemnouni/portfolio-drought-monitoring/blob/2664d662aa1f39be7f2f2ecb97f435d24cdbbf14/reports/metrics.json">Held-out metrics</a></p>
</td>
<td width="50%" valign="top">
<a href="https://github.com/idriss-lemnouni/crop-yield-prediction"><img src="assets/projects/county-yield-benchmark.webp" width="100%" alt="Validation and final-test RMSE for four county maize-yield models"></a>
<h3><a href="https://github.com/idriss-lemnouni/crop-yield-prediction">Crop Yield Prediction</a></h3>
<p>Benchmarked US county maize forecasts from weather and soil against historical baselines, with a strictly chronological test.</p>
<p>On 2016–2018, XGBoost reached <strong>33.21 bu/acre RMSE</strong> against 26.79 for the county trend. The simple baseline won, and the analysis reports it.</p>
<p><sub>XGBoost · scikit-learn · SHAP</sub><br><a href="https://github.com/idriss-lemnouni/crop-yield-prediction/blob/6a59330c7743f68c27b239e70d774d62f4f1d099/reports/metrics.json">Evaluation results</a></p>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/idriss-lemnouni/nyc-trip-record-lakehouse"><img src="assets/projects/spark-partition-pruning.webp" width="100%" alt="Candidate Parquet files and local query timings for flat and day-partitioned layouts"></a>
<h3><a href="https://github.com/idriss-lemnouni/nyc-trip-record-lakehouse">NYC Trip Record Lakehouse</a></h3>
<p>Built a Spark pipeline for two official taxi snapshots with schema reconciliation, quality checks and an idempotent Airflow backfill.</p>
<p>Day partitioning cut candidate Parquet <strong>from 112.44 MB to 1.85 MB</strong> for one tested query, with identical aggregates.</p>
<p><sub>PySpark · Spark SQL · HDFS · Airflow</sub><br><a href="https://github.com/idriss-lemnouni/nyc-trip-record-lakehouse/blob/686aa62b4c1635f149b0d0e2cfe9ab5ddb67b99f/reports/spark-metrics.json">Local benchmark</a></p>
</td>
<td width="50%" valign="top">
<a href="https://github.com/idriss-lemnouni/agri-ml-platform"><img src="assets/projects/agri-ml-feature-importance.webp" width="100%" alt="Permutation importance for weather and shallow soil-moisture inputs"></a>
<h3><a href="https://github.com/idriss-lemnouni/agri-ml-platform">Agri ML Release and Monitoring</a></h3>
<p>Packaged a shallow soil-moisture screening model with experiment tracking, a checksum-bound release and a validated local API.</p>
<p>Replayed <strong>40 historical requests</strong> to exercise telemetry and input-shift diagnostics.</p>
<p><sub>FastAPI · MLflow · SQLite · Docker</sub><br><a href="https://github.com/idriss-lemnouni/agri-ml-platform/blob/54dfbec6cbdf6e46359523d34e6fa34bad979e46/reports/replay-monitoring.json">Local replay report</a></p>
</td>
</tr>
</table>

**More projects**

- **Computer vision** · [orchard fruit counting](https://github.com/idriss-lemnouni/orchard-fruit-counting-robustness), [crop parcel segmentation](https://github.com/idriss-lemnouni/parcel-crop-segmentation), [potato leaf triage](https://github.com/idriss-lemnouni/portfolio-plant-disease-detection)
- **Earth observation and GIS** · [WaPOR water productivity atlas](https://github.com/idriss-lemnouni/wapor-water-productivity-atlas), [Sentinel cloud-mask transfer](https://github.com/idriss-lemnouni/sentinel-cloud-mask-transfer-audit), [French parcel web map](https://github.com/idriss-lemnouni/portfolio-agricultural-webgis)
- **Agricultural science** · [Broadbalk wheat trial](https://github.com/idriss-lemnouni/broadbalk-longitudinal-trial-analysis), [soil carbon spatial transfer](https://github.com/idriss-lemnouni/soil-carbon-spatial-transfer), [pollinator distribution models](https://github.com/idriss-lemnouni/portfolio-pollinator-modeling), [crop water demand](https://github.com/idriss-lemnouni/crop-water-demand)
- **Data engineering** · [river gauge event replay](https://github.com/idriss-lemnouni/river-gauge-event-replay), [agricultural data quality](https://github.com/idriss-lemnouni/agri-data-quality), [agri-food trade warehouse](https://github.com/idriss-lemnouni/agrifood-trade-exposure-warehouse)
- **Forecasting and applied ML** · [soil-moisture forecasting](https://github.com/idriss-lemnouni/agriculture-time-series), [grid load transfer](https://github.com/idriss-lemnouni/grid-load-transfer-benchmark), [credit risk calibration](https://github.com/idriss-lemnouni/portfolio-credit-risk), [scientific evidence retrieval](https://github.com/idriss-lemnouni/scientific-evidence-retrieval-audit)

<p align="center">✦ ─────────────────────────────── ✦</p>

## The toolkit, by pipeline stage

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/stack/stack-dark.svg">
  <img src="assets/stack/stack-light.svg" width="100%" alt="Technology stack by pipeline stage. Acquire and map: Google Earth Engine, GDAL and Rasterio, QGIS, Leaflet. Stream and store: Apache Kafka, Hadoop HDFS, Cassandra, PostgreSQL and PostGIS, TimescaleDB, SQLite. Process: Apache Spark, pandas, NumPy, Apache Airflow. Model: PyTorch, scikit-learn, R with mgcv and nlme, MLflow, kriging and variograms. Serve and ship: FastAPI, Flask, Qdrant, Docker Compose, GitHub Actions. Languages: Python, R, SQL, JavaScript.">
</picture>

**How I work.** I record where data comes from and report gaps before joining or modelling. I hold out time periods or locations when the question demands it, and compare every model with a simple baseline. Scripts, tests and results stay together, including the results where the baseline wins.

<p align="center">✦ ─────────────────────────────── ✦</p>

## Background

| Period | Study and work |
| --- | --- |
| 2026–2027 | **IAV Hassan II**, Rabat · Engineering programme, year 3: Data Science Applied to Agriculture. Degree expected in 2027. |
| 2025–2026 | IAV Hassan II · Year 2: Data Science |
| 2024–2025 | IAV Hassan II · Year 1: General Agronomy |
| 2022–2024 | Preparatory classes, agronomy track |
| July 2026 | **Data Science & Precision Irrigation intern, ARVUM.** Cleaned and analysed field and sensor data for a mandarin orchard (Afourer variety) to guide irrigation. |
| Dec 2024 – Apr 2025 | Farm operations intern, El Aouamra, Larache. Crop management, pest and disease monitoring, cost and revenue analysis. |

Arabic (native) · French (B2, DELF) · English (C1)

<p align="center">✦ ─────────────────────────────── ✦</p>

## Momentum

<table>
<tr>
<td width="50%" valign="top">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="metrics/isocalendar-dark.svg">
  <img src="metrics/isocalendar-light.svg" width="100%" alt="Isometric calendar of public contributions over the last year, with streak and daily average">
</picture>
</td>
<td width="50%" valign="top">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="metrics/languages-dark.svg">
  <img src="metrics/languages-light.svg" width="100%" alt="Languages by bytes of code across public repositories, with the share of each">
</picture>
</td>
</tr>
</table>

<sub>Updated every day by <a href=".github/workflows/metrics.yml">GitHub Actions</a>: the calendar with <a href="https://github.com/lowlighter/metrics">lowlighter/metrics</a>, the languages panel with <a href="scripts/languages.py">a short script</a> over the public API. Language shares count code bytes and leave out notebooks and markup, so they describe this account, not proficiency.</sub>

<p align="center">✦ ─────────────────────────────── ✦</p>

<img src="assets/header/closing.svg" width="100%" alt="Open to end-of-studies internships. Let's put field data to work: data science, Earth observation and data engineering for agriculture and the environment, based in Rabat.">

<p align="center"><a href="https://www.linkedin.com/in/idrisslemnouni">LinkedIn</a> · <a href="mailto:idrisslemnouni@gmail.com">Email</a> · <a href="https://github.com/idriss-lemnouni?tab=repositories">All repositories</a></p>
