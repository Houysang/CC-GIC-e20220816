# Cloud Lab 10 Submission — Infrastructure as Code

- **Student name:** GUOV Houysang
- **Student ID:** e20220816
- **Learner Lab user name:** voclabs/user5619307=GUOV_HOUYSANG
- **Where I ran Terraform** (Windows/WSL/macOS/Linux, Terraform version): Linux (AWS CloudShell), Terraform v1.9.8
- **Date completed:** December 26, 2026

---

## Part 10.1 — AWS CloudFormation

### Stack created

![Stack resources](images/01-cf-resources.png)

![Stack outputs](images/02-cf-outputs.png)

![First instance in the browser](images/03-cf-browser.png)

### Stack updated

![Resources after the update](images/04-cf-updated-resources.png)

![Outputs after the update](images/05-cf-updated-outputs.png)

![Second instance in the browser](images/06-cf-second-browser.png)

Templates: [original](cloudformation/CloudFormation_Lab_Template.yaml) · [updated](cloudformation/CloudFormation_Lab_Updated_Template.yaml)

---

## Part 10.2 — Terraform

### S3 bucket, object and policy

![terraform apply: bucket](images/07-tf-s3-apply.png)

![terraform apply: index.html](images/08-tf-object-apply.png)

![index.html in the bucket](images/09-tf-s3-ls.png)

![Bucket policy](images/10-tf-bucket-policy.png)

### Lambda function and function URL

![terraform apply: Lambda](images/11-tf-lambda-apply.png)

![function_url output](images/12-tf-function-url.png)

![Function URL in the browser](images/13-tf-function-url-browser.png)

### EC2 instance

![Security group port 3000](images/14-tf-security-group.png)

![public_ip output](images/15-tf-public-ip.png)

![React app](images/16-tf-react-app.png)

My Terraform code: [main.tf](terraform/main.tf) · [lambda.py](terraform/lambda.py) · [index.html](terraform/index.html)

---


## Questions

**1. In the CloudFormation Changeset preview of the update, which resources were added, and was the first instance changed or replaced? How can you tell?**

The update added `SecondSecurityGroup` and `SecondInstance`. The first instance was not changed or replaced because the Changeset preview showed the new resources being added without replacing the original `Instance`.

**2. To remove everything in Part 10.1 you deleted one stack. What is the advantage compared with deleting each resource in the console?**

Deleting the stack removes all resources managed by CloudFormation together. It is easier, faster and helps avoid forgetting to delete individual resources.

**3. Why did you run `terraform init` again before creating the Lambda function?**

I ran `terraform init` again because the configuration needed the Archive provider to package the Lambda Python file into a ZIP file. Initialization downloads the required provider and prepares the Terraform working directory.

**4. What is stored in `terraform.tfstate`, and why must it not be committed to Git?**

The `terraform.tfstate` file stores information about the resources Terraform manages, including their IDs, attributes and current state. It should not be committed to Git because it may contain sensitive information about the infrastructure and could expose private details.

**5. The `aws_s3_bucket_acl` block has a `depends_on`. What would go wrong without it?**

Without `depends_on`, Terraform might try to create the bucket ACL before the ownership controls and public access settings are ready. This could cause an error when applying the configuration.

**6. Compare CloudFormation and Terraform: name one thing they have in common and one difference you noticed in this lab.**

Both CloudFormation and Terraform use Infrastructure as Code to create and manage AWS resources automatically.

One difference is that CloudFormation uses YAML templates and manages resources through AWS stacks, while Terraform uses HCL configuration files and commands such as `init`, `plan`, `apply` and `destroy`.

## Problems and how I solved them (optional)

One challenge was configuring Terraform and connecting it to my AWS Learner Lab account. I checked my AWS credentials and Terraform configuration, then ran the commands again. After correcting the configuration, Terraform successfully created the required resources.

## AI note (optional)

AI suggested checking the Terraform configuration and resource dependencies before running `terraform apply`. I followed the suggestion and checked the configuration before applying it. The resources were created successfully.

## Clean up

- [x] Stack `cf-lab-stack` deleted.
- [x] `terraform destroy` finished with *Destroy complete*.
