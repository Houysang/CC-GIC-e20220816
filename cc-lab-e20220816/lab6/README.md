
# Cloud Lab 6 Submission — S3 Events with AWS Lambda

- **Student name:** GUOV Houysang
- **Student ID:** e20220816
- **Learner Lab username:** voclabs/user5619307=GUOV_HOUYSANG
- **Bucket name:** my-bucket-446661288761
- **Date completed:** December 14, 2026

---

## Files sorted by type

![Uploaded file moved into its type folder](images/01-s3-organized.png)

I uploaded a JPG image to my S3 bucket. The Lambda function automatically created a `jpg` folder and moved the image into it.

## CloudWatch logs

![CloudWatch log events](images/02-cloudwatch-logs.png)

CloudWatch showed the message `We have 1 jpg file(s).`, confirming that the Lambda function worked successfully.

## Function code

My function code is in [lambda_function.py](lambda_function.py).

---

## Questions

### 1. Describe, step by step, what happens from the moment you click Upload until the log line appears in CloudWatch. Name each AWS service involved.

First, I upload an image to my Amazon S3 bucket. S3 detects the new file and sends an event notification to AWS Lambda.

Next, Lambda runs my Python function. The function checks the file extension, copies the image into a folder named after its file type, and deletes the original file.

After that, the function counts the files and prints the result. Finally, Amazon CloudWatch Logs stores the message so I can check whether the function worked correctly.

### 2. Why was the trigger limited to PUT events? What would happen with All object create events?

I selected PUT events so the Lambda function would only run when a new file was uploaded.

If I selected All object create events, the function could also run when it copied a file into the same bucket. This could cause the function to trigger itself again and process the file repeatedly.

### 3. The function uses `LabRole`. Which two permissions does this role need for the function to work?

The `LabRole` needs two main types of permissions:

- **Amazon S3 permissions:** Allow Lambda to list, read, copy, and delete files in the S3 bucket.
- **Amazon CloudWatch Logs permissions:** Allow Lambda to create log streams and write log messages.

These permissions allow the function to organize files and save its results in CloudWatch.

### 4. You never started or stopped a server in this lab. Who runs your code, and what do you pay for?

AWS Lambda runs my Python code automatically when an event occurs. I do not need to manage a server.

I generally pay based on the number of requests and the time and memory used when the function runs. S3 storage and CloudWatch Logs usage may also have charges.

---

## Problems and how I solved them

At first, I selected **All object create events**, which caused errors when Lambda copied files. I checked CloudWatch and changed the trigger to **PUT events only**. After that, the function worked correctly.

## AI note

AI suggested changing the trigger to **PUT events only**. I followed the suggestion and tested it by uploading another JPG image. The file was moved successfully, and CloudWatch confirmed that it worked.

## Clean up

- [x] Lambda function deleted.
- [x] S3 bucket emptied and deleted.
