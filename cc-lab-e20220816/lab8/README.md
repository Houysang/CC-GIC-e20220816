# Cloud Lab 8 Submission — Cost Estimation

- **Student name:** GUOV Houysang
- **Student ID:** e20220816
- **Date completed:** December 26, 2026
- **Public estimate link:** https://calculator.aws/#/estimate?id=208f155162122f2886aa0e92b67ba022105cef1f
- **CSV export:** [estimate.csv](estimate.csv)

---

## 1. Services added

![My Estimate with three services](images/01-services-added.png)

## 2. Load balancer configuration

![Elastic Load Balancing configuration](images/02-load-balancer.png)

## 3. EC2 configuration

![EC2 configuration](images/03-ec2.png)

## 4. Cost summary

![Estimate summary](images/04-summary.png)

| Service | Monthly cost (USD) | 12-month cost (USD) |
|---|---:|---:|
| Elastic Load Balancing | $51.47 | $617.64 |
| Amazon EC2 | $32.19 | $386.28 |
| Amazon RDS for MySQL | $285.07 | $3,420.84 |
| **Total** | **$368.73** | **$4,424.76** |

## 5. CSV export

![CSV export](images/05-csv-export.png)

## 6. Shared link

![Share dialog](images/06-share-link.png)

---

## Questions

**1. Which service costs the most in your estimate? Give one reason from its configuration.**

Amazon RDS for MySQL costs the most at $285.07 per month. One reason is that I selected the Multi-AZ deployment option, which provides a standby database in another Availability Zone for higher availability.

**2. Change the RDS deployment from Multi-AZ to Single-AZ (do not save it in your shared estimate). How does the RDS cost change, and what do you lose by choosing Single-AZ?**

The RDS cost decreases when changing from Multi-AZ to Single-AZ because Single-AZ does not require a standby database instance in another Availability Zone.

The Single-AZ estimated monthly cost is **$[enter the amount]**. This is a saving of **$[enter the difference] per month** compared with Multi-AZ.

However, Single-AZ provides less availability and does not have the same automatic failover protection if the database instance or Availability Zone becomes unavailable.

**3. The EC2 workload uses Daily spike traffic (1 instance, 2 at peak). Why is this cheaper than running 2 instances all the time?**

Daily spike traffic uses only one instance during normal periods and increases to two instances during peak periods. This is cheaper because it avoids paying for two instances all the time when the extra capacity is not needed.

**4. Why is it useful to estimate the cost of an architecture before deploying it?**

Estimating costs before deployment helps us understand the expected monthly expenses, plan our budget, compare different AWS services and configurations, and avoid unexpected costs.

## AI note (optional)

AI suggested checking the AWS service configurations before saving the estimate. I followed the suggestion and verified the settings for Elastic Load Balancing, EC2, and RDS. The estimate showed all three services with their expected monthly costs.