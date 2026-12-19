# Patch Compliance Light Board

An AWS-based patch compliance monitoring project that evaluates EC2 server patch status using AWS Systems Manager and represents compliance through a three-colour LED dashboard.

## Live Dashboard

**[Open Patch Compliance Light Board](http://patch-compliance-dashboard-861235292209.s3-website-us-east-1.amazonaws.com/)**

The dashboard is hosted using Amazon S3 Static Website Hosting.

## Project Overview

The project uses AWS Lambda and AWS Systems Manager to retrieve EC2 patch compliance information, evaluate the patch status, and publish the result to AWS IoT Core.

The dashboard provides a visual representation of server compliance.

## LED Status Indicators

| LED | Status | Meaning |
|---|---|---|
| Green | Compliant | No missing or failed patches detected |
| Yellow | Pending | Missing patches or pending reboot |
| Red | Non-compliant | Critical non-compliance or patch failures |

## AWS Architecture

1. Amazon EC2 - Server being monitored.
2. AWS Systems Manager Patch Manager - Collects patch compliance information.
3. AWS Lambda - Executes the Python compliance-checking function.
4. AWS IoT Core - Receives published compliance status through MQTT.
5. Amazon S3 - Hosts the dashboard website.

## Technologies Used

- Amazon Web Services (AWS)
- Amazon EC2
- AWS Systems Manager (SSM)
- AWS Lambda
- AWS IoT Core
- Amazon S3
- Python
- Boto3
- HTML5
- CSS3
- JavaScript

## Project Files

| File | Description |
|---|---|
| index.html | Dashboard structure |
| style.css | Dashboard styling and responsive layout |
| script.js | LED indicators and summary calculations |
| cc.py | Python Lambda function for patch compliance evaluation |

## Lambda Configuration

Configure the following environment variables in AWS Lambda:

- AWS_REGION = us-east-1
- INSTANCE_ID = Your EC2 instance ID
- IOT_ENDPOINT = Your AWS IoT Core data endpoint
- IOT_TOPIC = patch/compliance/status

The Lambda execution role requires appropriate permissions to describe EC2 patch states through Systems Manager and publish messages to AWS IoT Core.

AWS credentials should be provided through the Lambda execution role, not hardcoded in the source code.

## Patch Compliance Evaluation

The Python function checks:

- Installed patches
- Missing patches
- Critical non-compliant patches
- Failed patches
- Pending reboot status
- Last successful patch scan

Patch scan information older than 24 hours is treated as unavailable for compliance evaluation.

## Current Dashboard Implementation

The HTML, CSS and JavaScript dashboard currently uses predefined demonstration data for its three server indicators.

The Python Lambda function separately evaluates EC2 patch compliance and publishes its result to AWS IoT Core.

A live frontend subscription to AWS IoT Core is not currently implemented in the supplied JavaScript.

## Running Locally

1. Clone this repository.
2. Open the project folder.
3. Open index.html in a browser.

The frontend demonstration dashboard can run without AWS credentials.

## Author

**Vishwanath Harika**

GitHub: [VishwanathHarika17](https://github.com/VishwanathHarika17)
