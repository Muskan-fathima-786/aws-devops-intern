# AWS S3 Static Portfolio Website

## Project overview
This project is a personal portfolio website prepared as part of Module 03: Amazon S3 & Cloud Storage. It uses HTML and CSS and is intended to demonstrate the workflow for hosting a static website with Amazon S3.

## Objectives
- Understand S3 buckets and objects.
- Learn about S3 storage classes.
- Create and configure an S3 bucket.
- Upload and manage website files.
- Understand basic S3 access control.
- Learn how to enable static website hosting.

## Technologies
- HTML5
- CSS3
- Amazon S3 (deployment step)
- Git and GitHub

## Project structure
```text
aws-s3-static-website/
├── index.html
├── style.css
├── README.md
└── screenshots/
```

## Run locally
1. Download or clone this repository.
2. Keep `index.html` and `style.css` in the same folder.
3. Open `index.html` in a web browser.

## Amazon S3 deployment steps
1. Sign in to the AWS Management Console and open Amazon S3.
2. Create a globally unique bucket in your chosen AWS Region.
3. Upload `index.html` and `style.css`.
4. Open the bucket Properties and enable Static website hosting.
5. Set `index.html` as the index document.
6. Configure access carefully. For a public S3 website endpoint, the website objects must be readable by visitors. Only use public read access for non-sensitive website content in a dedicated bucket. Never grant public write or delete access.
7. Open the bucket website endpoint and test the page.

For production use, consider keeping S3 Block Public Access enabled and serving the site through Amazon CloudFront with Origin Access Control.

## Deployment status
**Source code prepared. AWS deployment is not confirmed.** Update this section only after you have actually created and tested your S3 website.

## Screenshots
Add your own genuine project screenshots to the `screenshots/` folder after completing each step. Do not use sample screenshots as proof of your deployment.

## Author
Muskan Fathima
