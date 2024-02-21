# Boston 311 Service Analysis Project
[Team Members](./team-info-page)

## Table of Contents
1. [Introduction](#introduction)
2. [Project Goal](#project-goal)
3. [Project Overview](#project-overview)
4. [Problem Statement](#problem-statement)
5. [Documentation](#documentation)
   - [How to Access the Data](#how-to-access-the-data)
   - [Getting Started](#getting-started)
6. [What the Team Did](#what-the-team-did)
   - [Base Project Analysis](#base-project-analysis)
   - [Extension Project Analysis](#extension-project-analysis)
   - [Data Folders](#data-folders)
   - [Visualization Folders](#visualization-folders)
   - [Deliverables Folder](#deliverables-folder)
7. [Future Users](#future-users)

## Introduction
This project aims to provide the city of Boston with a comprehensive analysis of how citizens use Boston’s 311 Service and its effectiveness in resolving issues. Our team has diligently analyzed usage patterns, response times, and resolution rates of the 311 service, assessing its impact on the community and identifying areas where it serves as a crucial resource.

## Project Goal
The goal of this project is to assist the City of Boston in analyzing the performance of its 311 Service. We aim to uncover potential weaknesses and provide data-driven recommendations to enhance the service's efficiency and effectiveness, ultimately improving city operations and resident satisfaction.

## Project Overview
- **Usage Patterns Analysis:** We delved into how the 311 service is utilized by the community.
- **Response Times and Resolution Rates:** We evaluated the efficiency of the service in addressing issues reported by citizens.
- **Community Impact Assessment:** Our analysis also included examining the role of 311 in serving community needs and its overall impact.
- **Identification of Crucial Areas:** We have pinpointed areas where the 311 service is particularly vital for the community.

## Problem Statement
The City of Boston's 311 Service is a critical non-emergency communication channel for its citizens. The effectiveness of this system is key to maintaining the city's operations and ensuring resident satisfaction. Our project's objective is to analyze various aspects of the service to evaluate its effectiveness and to identify opportunities for improvement.
## Documentation

### How to Access the Data
- **Base Project Data:** Downloadable from [Boston’s 311 website](https://data.boston.gov/dataset/311-service-requests).
- **Extension Project Data:** The [Climate Ready Boston Social vulnerability Index Data](https://data.boston.gov/dataset/climate-ready-boston-social-vulnerability) and  [US Census Geographical Boundary Info](https://www.census.gov/geographies/mapping-files/time-series/geo/tiger-line-file.html) can be downloaded from their respective websites.
- **About the data:** To read about what the data represents and how we used it, refer to our Delvierable 5 Report in the deliverables folder in this repository.

### Getting Started
1. **Clone the Repository:** Clone our GitHub repository to your local machine.
2. **Download the Data:** Based on your interest (base or extension project), download the data into the respective data folder within the repository.
3. **Run the Code:** Execute the notebooks and python files contained in the repository to reproduce our findings.

## What the Team Did

### Base Project Analysis
Our team conducted a thorough analysis of Boston’s 311 Service data, looking at annual request volumes, common service requests, and case status trends. This analysis was segmented into specific areas of inquiry, each captured in dedicated notebook files:

- [Q1-and-Q8-Total-Volume-and-Status-of-Requests-Per-Year.ipynb](./base-project-analysis/Q1-and-Q8-Total-Volume-and-Status-of-Requests-Per-Year.ipynb): This notebook contains our work on tracking the total number of service requests per year and analyzing the status of these requests, providing insight into the overall usage trends and resolution rates of the service.
- [Q2-Most-Common-Service-Requests-Overall-And-By-Neighborhood.ipynb](./base-project-analysis/Q2-Most-Common-Service-Requests-Overall-And-By-Neighborhood.ipynb): In this notebook, we delve into the types of service requests that are most common, both across the city and within individual neighborhoods, highlighting how community needs vary across Boston.
- [Q3-Case-Volume-Change-By-Submission-Channel-Source.ipynb](./base-project-analysis/Q3-Case-Volume-Change-By-Submission-Channel-Source.ipynb): This file examines how the method of submission for service requests has shifted over time, which helps to understand citizen engagement with different 311 service channels.
- [Q4-Average-Daily-Contacts-Per-Year.ipynb](./base-project-analysis/Q4-Average-Daily-Contacts-Per-Year.ipynb): Our team analyzed the average number of daily contacts to the 311 service, offering a day-to-day perspective on service usage.
- [Q5-Volume-Of-Top-5-Request-Types.ipynb](./base-project-analysis/Q5-Volume-Of-Top-5-Request-Types.ipynb): This notebook focuses on the most frequent types of service requests, which informs the prioritization of resources and responses.
- [Q6-and-Q7-Average-Resolution-Time-By-Queue-and-Neighborhood.py](./base-project-analysis/Q6-and-Q7-Average-Resolution-Time-By-Queue-and-Neighborhood.py): A Python script rather than a notebook, this file contains our analysis of resolution times by service department and neighborhood, shedding light on efficiency and area-specific service quality.

### Extension Project Analysis
The extension project built upon the base project by incorporating social vulnerability data, to understand how the 311 service is used by different demographic groups within Boston:

- [Exploratory-Data-Analysis.ipynb](./extension-project-analysis/Exploratory-Data-Analysis.ipynb): Here, we conducted preliminary analysis on the combined data sets to identify initial patterns and correlations.
- [Q1-Common-Requests-In-High-Social-Vulnerability-Neighborhoods.ipynb](./extension-project-analysis/Q1-Common-Requests-In-High-Social-Vulnerability-Neighborhoods.ipynb): This notebook specifically looks at service requests in neighborhoods identified as having high social vulnerability.
- [Q2-Patterns-In-311-Requests-By-Social-Vulnerability.ipynb](./extension-project-analysis/Q2-Patterns-In-311-Requests-By-Social-Vulnerability.ipynb): We explored the differences in 311 requests between areas of varying social vulnerability.
- [Q3-Highest-Socially-Vulnerability-vs-Highest-311-Call-Volume.py](./extension-project-analysis/Q3-Highest-Socially-Vulnerability-vs-Highest-311-Call-Volume.py): In this script, we compared neighborhoods with high numbers of socially vulnerable groups against those with high volumes of 311 calls.
- [Q4-Correlation-Between-Social-Vulnerability-And-311-Call-Volume.ipynb](./extension-project-analysis/Q4-Correlation-Between-Social-Vulnerability-And-311-Call-Volume.ipynb): This notebook investigates the relationship between social vulnerability factors and the frequency of 311 service requests.
- [Q5-311-Calls-and-Social-Vulnerability-By-Census-Tract.ipynb](./extension-project-analysis/Q5-311-Calls-and-Social-Vulnerability-By-Census-Tract.ipynb): Here, we conducted a granular analysis of 311 calls in relation to social vulnerability at the census tract level.

### Data Folders
Each project folder contains a `data` subfolder where all relevant datasets are stored. These datasets were used in our notebooks and scripts to produce the analyses.

### Visualization Folders
For the base project, `Q6-and-Q7-Average-Resolution-Time-By-Queue-and-Neighborhood-Visualizations` contains the visual output of our analysis on resolution times. For the extension project, `Q1-and-Q5-map-visualizations` houses the visual representations, including maps, that correlate social vulnerability data with 311 service usage.

### Deliverables Folder
This folder is a compilation of all our reports, presentations, and documents that we have delivered throughout the project timeline. It serves as a comprehensive record of our findings and methodologies.


## Future Users
For anyone interested in building upon our work or utilizing our findings, the repository is designed to be user-friendly and self-explanatory. Ensure you follow the steps in the 'Getting Started' section to fully utilize our research.