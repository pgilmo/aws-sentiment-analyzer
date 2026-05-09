# 🧠 AWS Sentiment Analyzer (Serverless)

This project implements an automated architecture on AWS using **Terraform** to analyze the sentiment of text files uploaded to an S3 bucket.

## 🚀 Architecture

1.  **S3 Bucket:** Acts as the entry point. Uploading a `.txt` file triggers an event.
2.  **Lambda Function:** A central processor written in Python 3.12 that reads the file content.
3.  **Amazon Comprehend:** An AI service that analyzes the text to determine if the sentiment is Positive, Negative, Neutral, or Mixed.
4.  **DynamoDB:** Stores the final results (ID, Bucket, Key, partial content, sentiment score, and timestamp).

## 🛠️ Prerequisites

* [Terraform](https://www.terraform.io/downloads.html) installed.
* [AWS CLI](https://aws.amazon.com/cli/) configured with valid credentials.
* Python 3.12 (for local development).

## 🔧 Deployment

1.  Clone this repository:
    ```bash
    git clone [https://github.com/your-username/sentiment-analyzer.git](https://github.com/your-username/sentiment-analyzer.git)
    cd sentiment-analyzer
    ```

2.  Initialize Terraform:
    ```bash
    terraform init
    ```

3.  Review the execution plan:
    ```bash
    terraform plan
    ```

4.  Apply changes to create the infrastructure:
    ```bash
    terraform apply
    ```

## 🧪 How to test it

1.  Upload any text file (`.txt`) to the created bucket (`bucket-sentiment-analyzer-2026`).
2.  Wait a few seconds and check your **DynamoDB** table (`sentiment-analyzer-table`).
3.  You will see a new entry with the sentiment analysis performed by the AI!

## 🧹 Cleanup

To avoid unnecessary charges on your AWS account, destroy the infrastructure when you are finished:
```bash
terraform destroy