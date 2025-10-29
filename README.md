# 🛰️ AWSFaultTracker – Real-Time AWS Service Health Monitoring System

## 📘 Overview

**AWSFaultTracker** is an intelligent data engineering and analytics project designed to monitor, collect, and analyze **AWS service fault and outage data** in real time.

This project automates fetching updates from the **AWS Service Health Dashboard**, transforms and stores structured fault data, and provides real-time visualization and alerts.

Built using **Python**, **AWS Glue (PySpark)**, and **Terraform**, this project integrates seamlessly with the AWS ecosystem for reliable and scalable fault monitoring.

---

## ⚙️ Key Features

✅ **Automated Data Ingestion** – AWS Lambda fetches live service status and stores raw data in S3.
✅ **ETL Pipeline (Glue)** – Cleans, parses, and transforms XML health data into structured CSV/Parquet format.
✅ **Data Warehouse Integration** – Optionally load processed data into **Amazon Redshift** for long-term analytics.
✅ **Real-Time Alerts** – SNS notifications for outages or performance degradation.
✅ **Interactive Dashboard** – Visualize AWS fault trends with Streamlit.
✅ **Infrastructure as Code (IaC)** – Terraform scripts to provision and manage all AWS resources.

---

## 🧩 Project Architecture

```
                ┌────────────────────────┐
                │  AWS Service Health API │
                └──────────┬──────────────┘
                           │
                    [Lambda Fetcher]
                           │
                    Stores Raw XML to
                           │
                         [S3 Bucket]
                           │
                    Trigger Glue ETL Job
                           │
                  [Glue Transform (PySpark)]
                           │
                    Output CSV/Parquet to
                           │
                         [S3 Bucket]
                           │
                      Optional Load to
                           │
                       [Redshift DW]
                           │
                     Visualize in
                     [Streamlit App]
                           │
                      Notify via SNS
```

---

## 🧠 Tech Stack

**Languages & Frameworks**

* Python (Boto3, Requests, Streamlit)
* PySpark (AWS Glue)
* Terraform (Infrastructure as Code)

**AWS Services**

* AWS Lambda
* AWS Glue
* Amazon S3
* Amazon Redshift *(optional)*
* Amazon CloudWatch
* Amazon SNS

---

## 📁 Project Structure

```
AWSFaultTracker/
│
├── lambda_fetch_status.py       # Lambda to fetch AWS health data
├── glue_transform_job.py        # PySpark script for ETL in Glue
├── streamlit_dashboard.py       # Local dashboard visualization
├── sns_alerts.py                # SNS and Slack alert handlers
├── config.json                  # Configuration file
├── requirements.txt             # Python dependencies
├── terraform/                   # Terraform IaC scripts
│   ├── main.tf
│   ├── variables.tf
│   └── outputs.tf
└── README.md                    # Project documentation
```

---

## ⚙️ Setup & Installation

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/AWSFaultTracker.git
cd AWSFaultTracker
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
source venv/bin/activate   # Linux/Mac
venv\Scripts\activate      # Windows
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure AWS

Ensure you have the **AWS CLI** installed and configured:

```bash
aws configure
```

### 5. Deploy Infrastructure

```bash
cd terraform
terraform init
terraform apply
```

### 6. Run Locally (Optional Streamlit Dashboard)

```bash
streamlit run streamlit_dashboard.py
```

---

## 📊 Output

* Raw AWS health XML → Stored in S3
* Processed CSV/Parquet → Stored in S3
* Dashboard → Real-time AWS fault analytics
* SNS Alerts → Triggered during service outages

---

## 🚀 Future Enhancements

* Integration with **QuickSight** for BI reporting
* Add multi-region fault analytics
* Extend monitoring to Azure and GCP for cross-cloud visibility

---

## 👨‍💻 Author

**Harsh Sonkar**
AWS Data Engineer | Machine Learning Enthusiast | Cloud Developer
📧 Email: [contact.harshsonkar@gmail.com](mailto:contact.harshsonkar@gmail.com)
🔗 [LinkedIn](https://www.linkedin.com/in/harsh-sonkar-232573250/)

---

## 🏷️ License

This project is licensed under the MIT License – feel free to use, modify, and build upon it with attribution.

---
