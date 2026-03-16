\# Retail Store Clustering \& Product Allocation



\## Overview

This project segments retail stores into groups with similar sales and customer behaviour, then recommends product allocation strategies for each store cluster.



\## Business Problem

Retailers need to understand which stores behave similarly so they can optimize assortment, inventory allocation, promotional strategy, and premium product placement.



\## Objective

Cluster stores using operational and commercial metrics, profile the clusters, and generate product allocation recommendations for each segment.



\## Files

\- `generate\_store\_data.py` — creates synthetic store-level retail data

\- `store\_clustering.py` — performs clustering, profiling, and recommendation generation

\- `store\_clustering\_data.csv` — synthetic store dataset

\- `outputs/cluster\_profiles.csv` — average metrics by cluster

\- `outputs/store\_clusters\_with\_recommendations.csv` — store-level cluster assignments and recommendations

\- `outputs/store\_clusters.png` — PCA cluster visualization

\- `outputs/cluster\_sales\_profile.png` — average sales by cluster



\## Features Used

\- average monthly sales

\- average basket size

\- monthly customer count

\- premium product mix

\- promotion response rate

\- stockout rate



\## Methods

\- StandardScaler

\- K-Means Clustering

\- PCA for visualization



\## Business Value

This project helps retailers:

\- identify store segments

\- tailor assortment by store type

\- improve product allocation

\- align premium and promotional ranges to local demand

\- reduce over-assortment and under-assortment



\## How to Run

```bash

python generate\_store\_data.py

python store\_clustering.py

