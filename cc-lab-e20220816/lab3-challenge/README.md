
# Cloud Lab 3 Challenge Submission — Secure S3 Bucket

- **Student name:** GUOV Houysang
- **Student ID:** e20220816
- **Learner Lab user name:** voclabs user5619307=GUOV_HOUYSANG
- **Bucket name:** clab-datastore-446661288761
- **Date completed:** December 26, 2026

---

## 1. Bucket

![Bucket list](images/01-bucket.png)

## 2. Object ownership

![Object Ownership](images/02-object-ownership.png)

## 3. Public access policy

![Bucket policy](images/03a-bucket-policy.png)

![Public object loaded in the browser](images/03b-public-object.png)

![Private object denied](images/03c-private-object.png)

My policy is in [bucket-policy.json](bucket-policy.json).

**Explanation:** The `Resource` line ending with `public/*` limits the public read permission to objects inside the `public/` folder. Objects outside this folder do not receive public access from this policy.

## 4. Versioning

![Versioning enabled](images/04-versioning.png)

## 5. Lifecycle rule

![Lifecycle rule](images/05-lifecycle.png)

---

## Questions

**1. You turned off parts of Block Public Access for this bucket. Why was that needed, and why is it still safe for the objects outside `public/`?**

I turned off the required Block Public Access settings so the bucket policy could allow public access. It is still safe for objects outside `public/` because the policy only allows public access to objects inside that folder.

**2. What is a noncurrent version? Give an example from your own test.**

A noncurrent version is an older version of an object that is kept after the object is updated. For example, when I uploaded a new version of the same file, the previous version became a noncurrent version.

**3. Why move noncurrent versions to S3 Standard-IA instead of deleting them?**

Moving noncurrent versions to S3 Standard-IA helps reduce storage costs while keeping older versions available. They can still be restored if needed, although retrieval costs may apply.

## AI note (optional)

AI suggested checking the bucket policy to make sure public access was limited to the `public/` folder. I followed the suggestion and tested a public object and a private object in the browser. The public object loaded successfully, while access to the private object was denied.

## Clean up

- [x] All object versions deleted and the bucket deleted.
