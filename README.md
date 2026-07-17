# 💰 Automated AWS Cost Optimizer using Lambda

An automated serverless solution that helps reduce AWS costs by automatically stopping idle EC2 instances. The project uses **Amazon EventBridge Scheduler** to trigger an **AWS Lambda** function at regular intervals. The Lambda function checks for EC2 instances tagged with **AutoStop=True**, stops them, records the execution in **CloudWatch Logs**, and sends an email notification using **Amazon SNS**.

---

# 📖 Project Overview

Managing cloud resources manually can lead to unnecessary costs if EC2 instances remain running when not needed. This project automates that process by periodically checking EC2 instances and stopping only those explicitly marked for automatic shutdown.

The automation runs without any manual intervention and also sends an email notification whenever an instance is stopped.

---

# 🎯 Objectives

- Reduce unnecessary AWS costs.
- Automate EC2 instance management.
- Demonstrate serverless automation using AWS.
- Send email notifications after automation.
- Monitor execution using CloudWatch Logs.

---

# 🛠️ AWS Services Used

- AWS Lambda
- Amazon EC2
- Amazon EventBridge Scheduler
- Amazon SNS
- Amazon CloudWatch
- AWS IAM

---

# 💻 Technologies Used

- Python 3.x
- boto3 (AWS SDK for Python)
- AWS Lambda
- Git
- GitHub

---

# 📂 Project Structure

```
AutomatedCostOptimizer/
│
├── screenshots/
│   ├── scheduler.png
│   ├── ec2-running.png
│   ├── cloudwatch.png
│   ├── ec2-stopped.png
│   └── sns-email.png
│
├── lambda_function.py
├── requirements.txt
├── .gitignore
└── README.md
```

---

# ⚙️ Features

- ✅ Automatically checks EC2 instances
- ✅ Stops running instances tagged with **AutoStop=True**
- ✅ Executes automatically using EventBridge Scheduler
- ✅ Sends email notifications through Amazon SNS
- ✅ Stores execution logs in CloudWatch
- ✅ Fully serverless architecture

---

# 🏗️ Architecture

```
                 EventBridge Scheduler
                    (Every 1 Hour)
                           │
                           ▼
                    AWS Lambda Function
                           │
                           ▼
                Describe EC2 Instances
                           │
                           ▼
              Check Tag: AutoStop=True
                           │
                  ┌────────┴────────┐
                  ▼                 ▼
          Stop EC2 Instance    Skip Instance
                  │
                  ▼
            Amazon CloudWatch
                  │
                  ▼
              Amazon SNS
                  │
                  ▼
          Email Notification
```

---

# 🔄 Project Workflow

1. EventBridge Scheduler triggers the Lambda function every hour.
2. Lambda retrieves all EC2 instances using boto3.
3. It checks for instances with:
   - Running state
   - Tag `AutoStop=True`
4. Matching instances are stopped automatically.
5. CloudWatch stores execution logs.
6. Amazon SNS sends an email notification with the stopped instance details.

---

# 📸 Project Screenshots

## EventBridge Scheduler

<img src="screenshots/scheduler.png" width="900">

---

## EC2 Instance Before Automation

<img src="screenshots/ec2-running.png" width="900">

---

## CloudWatch Execution Logs

<img src="screenshots/cloudwatch.png" width="900">

---

## EC2 Instance After Automation

<img src="screenshots/ec2-stopped.png" width="900">

---

## Amazon SNS Email Notification

<img src="screenshots/sns-email.png" width="900">

---

# 🚀 Installation

## Clone the Repository

```bash
git clone https://github.com/YOUR_GITHUB_USERNAME/AutomatedCostOptimizer.git
```

---

## Navigate to the Project

```bash
cd AutomatedCostOptimizer
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Configure AWS Credentials

```bash
aws configure
```

Enter:

- AWS Access Key ID
- AWS Secret Access Key
- Region: `ap-south-1`
- Output Format: `json`

---

## Deploy

1. Create an AWS Lambda Function.
2. Copy `lambda_function.py` into the Lambda editor.
3. Attach the required IAM permissions:
   - AmazonEC2FullAccess
   - AmazonSNSFullAccess
4. Create an Amazon SNS Topic and Email Subscription.
5. Replace the SNS Topic ARN in the Lambda code.
6. Create an EventBridge Scheduler to invoke the Lambda every hour.

---

# 📚 Learning Outcomes

Through this project, I learned:

- Serverless Computing with AWS Lambda
- Event-driven Automation
- EC2 Management using boto3
- Amazon SNS Email Notifications
- Amazon EventBridge Scheduler
- CloudWatch Logging
- IAM Roles and Permissions
- AWS SDK (boto3)

---

# ⭐ If you found this project useful, consider giving it a Star!
