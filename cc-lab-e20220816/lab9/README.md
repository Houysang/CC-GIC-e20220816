# Cloud Lab 9 Submission — Amazon ECS

- **Student name:** GUOV Houysang
- **Student ID:** e20220816
- **Learner Lab user name:** voclabs/user5619307=GUOV_HOUYSANG
- **Build environment used:** Cloud9 / EC2 instance
- **Date completed:** December 26, 2026

---

## 1. Image in ECR

![ECR repository with the latest image](images/01-ecr-image.png)

## 2. Target group health

![Two healthy targets](images/02-target-health.png)

## 3. ECS service

![ecs-demo-service with 2 running tasks](images/03-ecs-service.png)

## 4. Load balancer

![ecs-demo-alb details](images/04-load-balancer.png)

## 5–6. Application in two Availability Zones

![Zone us-east-1a](images/05-app-zone-a.png)

![Zone us-east-1b](images/06-app-zone-b.png)

## Application files

- [app/app.py](app/app.py)
- [app/Dockerfile](app/Dockerfile)

---


## Questions

**1. Put these in the order they happen and say what each does: `docker push`, `docker build`, `docker login`, `docker tag`.**

The correct order is:

1. `docker login` – Connects Docker to the private Amazon ECR repository.
2. `docker build` – Builds a Docker image from the Dockerfile.
3. `docker tag` – Gives the image a name and ECR repository address.
4. `docker push` – Uploads the Docker image to Amazon ECR.

**2. What is the difference between the ECR repository, the ECS task definition, a task and the ECS service?**

- **ECR repository:** Stores Docker images.
- **Task definition:** Describes how to run a container, including its image, CPU, memory and port.
- **Task:** A running instance of a task definition.
- **ECS service:** Maintains the required number of running tasks and replaces tasks if they stop unexpectedly.

**3. `ecs-task-sg` allows port 5000 only from `alb-sg`. What would happen if you opened `http://<task-public-IP>:5000` directly in your browser? Why is this rule safer than allowing port 5000 from anywhere?**

The connection would be denied because `ecs-task-sg` only allows traffic from `alb-sg`. This is safer because users cannot directly access the containers from the internet. They must access the application through the load balancer.

**4. Why must the target group use the target type IP addresses for Fargate tasks?**

Fargate tasks use their own network interfaces and IP addresses. They do not run on EC2 instances that can be registered as instance targets. Therefore, the target group must use IP addresses to send traffic to the tasks.

**5. Stop one of the two tasks in the console (optional). What does the service do, and why?**

The ECS service automatically starts a replacement task to maintain the desired number of two running tasks. This helps keep the application available even when one task stops.

## Problems and how I solved them (optional)

One challenge was configuring the ECS service and connecting it to the load balancer. I checked the security groups, task definition and target group settings. After correcting the configurations, both tasks became healthy and the application worked successfully.

## AI note (optional)

AI suggested checking the ECS task configuration and load balancer settings if the application did not work. I followed the suggestion and checked the running tasks and target health. Both tasks became healthy, and I tested the application through the load balancer.

## Clean up

- [x] ECS service and cluster deleted.
- [x] Load balancer and target group deleted.
- [x] Cloud9 environment (or EC2 build instance) deleted.
- [x] ECR repository deleted.
- [x] Security groups `ecs-task-sg` and `alb-sg` deleted.
