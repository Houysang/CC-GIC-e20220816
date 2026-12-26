
# Cloud Lab 7 Submission — API Gateway and DynamoDB

- **Student name:** GUOV Houysang
- **Student ID:** e20220816
- **Learner Lab user name:** voclabs user5619307=GUOV_HOUYSANG
- **Date completed:** December 5, 2026

---

## 1. DynamoDB table

![Fruits table](images/01-dynamodb-table.png)

## 2. Table items

![Items in the Fruits table](images/02-dynamodb-items.png)

## 3. REST API resources

![API resources and methods](images/03-api-resources.png)

## 4. GET mapping template

![GET mapping template](images/04-get-mapping-template.png)

## 5. POST /fruit

![POST request](images/05-post-request.png)

## 6. GET /fruit/{name}

![GET request](images/06-get-request.png)

## 7. Stage and Invoke URL

![Stage v1](images/07-stage.png)

## Scripts

- [populate_table.py](populate_table.py)
- [get_fruit.py](get_fruit.py)
- [add_fruit.py](add_fruit.py)

---

## Questions

**1. `Apple / Red` and `Apple / Green` are two separate items. Why does DynamoDB accept two items with the same `Name`?**

DynamoDB accepts these items because the table uses a composite primary key with `Name` as the partition key and `Color` as the sort key. Each item has a unique combination of these two values, so both items can exist in the same table.

**2. Your API's `GET` method sends a `POST` request to DynamoDB. Explain why.**

The GET method allows users to request fruit information through the API. However, DynamoDB uses the HTTP POST method for its Query operation. API Gateway receives the GET request and sends a POST request to DynamoDB to retrieve the requested information.

**3. What does a mapping template do? Use your GET template as the example: where does each value come from?**

A mapping template converts the API request into a format that DynamoDB can understand. In my GET template, the fruit name comes from the URL path parameter, while the color comes from the query string parameter. These values are used to search for the matching item in DynamoDB.

**4. What happened when you called `GET /fruit/Apple` without the `color` parameter? Why?**

The request could not return the expected result because the color parameter was missing. My mapping template needed both the fruit name and color to create the DynamoDB Query request. Without the color value, the search could not be completed correctly.

**5. This API has no server and no Lambda function. Name one advantage and one limit of integrating API Gateway directly with DynamoDB.**

One advantage is that it reduces infrastructure complexity because there is no need to manage a server or Lambda function. One limitation is that it is less flexible when handling complex business logic because the request processing mainly depends on mapping templates.

---

## Problems and how I solved them (optional)

One challenge was configuring the API Gateway mapping template to send the correct values to DynamoDB. I checked the template and corrected the request parameters. After that, I tested the API again to check that it returned the expected results.

---

## AI note (optional)

AI suggested checking the DynamoDB mapping template to make sure the API passed the correct values to the table. I followed the suggestion and tested the GET and POST requests using the API Gateway test feature. Both requests worked successfully and returned the expected results.

---

## Clean up

- [x] `FruitsAPI` deleted.
- [x] `Fruits` table deleted.
