# Serverless Contact Form using AWS

## Project Overview

This project demonstrates a serverless contact form built using AWS cloud services. Users can submit their contact information through a web form, which is processed by AWS Lambda via Amazon API Gateway and stored in Amazon DynamoDB. The project follows a serverless architecture, eliminating the need to manage servers while providing a scalable and cost-effective solution.

---

## Features

- Serverless architecture using AWS
- Responsive contact form
- REST API with Amazon API Gateway
- Backend processing using AWS Lambda (Python)
- Data storage using Amazon DynamoDB
- IAM role for secure AWS service permissions
- JSON request and response handling
- Scalable and cost-effective cloud solution

---

## Technologies Used

- AWS Lambda
- Amazon API Gateway
- Amazon DynamoDB
- AWS IAM
- Python
- Boto3
- HTML5
- CSS3
- JavaScript

---

## Architecture

The following diagram illustrates the serverless architecture used in this project.

![Architecture](screenshots/architecture.png)

---

## Project Workflow

1. The user opens the contact form.
2. The user enters their name, email, phone number, and message.
3. The frontend sends the form data to Amazon API Gateway using an HTTP POST request.
4. API Gateway invokes the AWS Lambda function.
5. The Lambda function validates and processes the request.
6. The contact details are stored in Amazon DynamoDB.
7. Lambda returns a success response to the frontend.
8. The user receives a confirmation message.

---

## Project Structure

```text
serverless-contact-form/
│
├── index.html
├── style.css
├── script.js
├── code.py
├── README.md
│
└── screenshots/
    ├── architecture.png
    ├── contact-form.png
    ├── lambda-function.png
    ├── api-gateway.png
    ├── iam-role.png
    ├── dynamodb-items.png
    └── success-response.png
```

---

## AWS Services Used

### Amazon API Gateway

Receives HTTP requests from the contact form and securely invokes the AWS Lambda function.

### AWS Lambda

Executes the backend logic written in Python, validates the request, and stores the submitted data.

### Amazon DynamoDB

Stores contact form submissions in a NoSQL database.

### AWS IAM

Provides secure permissions for the Lambda function to access DynamoDB.

---

## API Details

**Method:** POST

**Content-Type:** application/json

### Sample Request

```json
{
  "name": "John Doe",
  "email": "john@example.com",
  "phone": "9876543210",
  "message": "Hello from AWS!"
}
```

### Sample Success Response

```json
{
  "message": "Data inserted successfully."
}
```

---

## Deployment Steps

### Step 1: Create a DynamoDB Table

Create a DynamoDB table to store contact form submissions.

### Step 2: Create an IAM Role

Create an IAM role with permission to access Amazon DynamoDB.

### Step 3: Create an AWS Lambda Function

Create a Lambda function and choose Python as the runtime.

### Step 4: Upload the Source Code

Upload the Python code containing the Lambda function logic.

### Step 5: Attach the IAM Role

Assign the IAM role to the Lambda function.

### Step 6: Create an API Gateway

Create a REST API using Amazon API Gateway.

### Step 7: Configure the POST Method

Create a POST method and integrate it with the Lambda function.

### Step 8: Enable CORS

Enable Cross-Origin Resource Sharing (CORS) for frontend communication.

### Step 9: Deploy the API

Deploy the API and copy the Invoke URL.

### Step 10: Connect the Frontend

Update the API endpoint URL inside the JavaScript file.

### Step 11: Test the Application

Submit the contact form and verify that the data is stored successfully in DynamoDB.

---

## Screenshots

### Project Architecture

![Architecture](screenshots/architecture.png)

---

### Contact Form

![Contact Form](screenshots/contact-form.png)

---

### AWS Lambda Function

![Lambda Function](screenshots/lambda-function.png)

---

### Amazon API Gateway

![API Gateway](screenshots/api-gateway.png)

---

### IAM Role

![IAM Role](screenshots/iam-role.png)

---

### Amazon DynamoDB Table

![DynamoDB](screenshots/dynamodb-items.png)

---

### Successful Response

![Success Response](screenshots/success-response.png)

---

## Learning Outcomes

Through this project, I learned how to:

- Build serverless applications using AWS.
- Create REST APIs with Amazon API Gateway.
- Develop backend logic using AWS Lambda.
- Store application data in Amazon DynamoDB.
- Configure IAM roles and permissions.
- Integrate frontend and backend services.
- Deploy and test cloud-based applications.

---

## Author

**Manya Gupta**

- GitHub: https://github.com/your-username
- LinkedIn: https://www.linkedin.com/in/your-profile
