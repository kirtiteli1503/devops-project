# Project 8: Static Website on AWS (S3 + CloudFront)

Live site: https://d3j6qtuvwmegul.cloudfront.net/

A simple website hosted in a private S3 bucket and served over HTTPS by CloudFront.

    visitor -> CloudFront (HTTPS, cached worldwide) -> private S3 bucket

## Files
- index.html, error.html, style.css: the website

## Key ideas
- The S3 bucket stays PRIVATE (Block Public Access ON)
- CloudFront reads it using Origin Access Control (OAC)
- CloudFront provides HTTPS and caching; S3 only stores files
- Use the bucket's normal endpoint, NOT the "static website hosting" endpoint (OAC does not work with that)

## Steps I followed
1. Created a private S3 bucket
2. Uploaded the three files
3. Created a CloudFront distribution with OAC and default root object index.html
4. Added the bucket policy CloudFront generated
5. Opened https://<id>.cloudfront.net

## Problems I solved
(add yours here)

## Clean up
Delete the distribution (disable first), then empty and delete the bucket.

