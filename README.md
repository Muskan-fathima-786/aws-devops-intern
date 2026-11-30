# Module 02: AWS IAM & EC2

## Objective
Practice IAM users, groups, roles, policies, and least privilege. Launch and configure an EC2 instance, connect to it, install Apache, and host a simple HTML page.

## What I practiced
- IAM users, groups, policies and roles
- Permissions and least-privilege access
- EC2 instance launch and configuration
- Security group inbound rules
- SSH connection to Linux
- Apache web-server installation
- Hosting a static HTML website

## IAM practice (console)
1. Sign in to AWS using your account's secure sign-in process. Avoid using the root account for routine work.
2. Open IAM. Review Users, User groups, Roles and Policies.
3. For a practice exercise, create a group named `EC2-ReadOnly-Practice` and attach the AWS managed `AmazonEC2ReadOnlyAccess` policy only if this level of access is appropriate for your learning account.
4. Create a practice user and add it to the group, or review an existing test user. Do not create access keys unless the lab requires them.
5. Review the permissions and discuss how least privilege means granting only the access needed.
6. Delete practice resources/users if they are no longer required.

## Launch EC2
1. Open EC2 in the AWS Console and select Launch instance.
2. Name: `module02-web-server`.
3. Select Amazon Linux 2023 AMI.
4. Choose a small instance type eligible for your account's current free-tier/credits, if available (for example, a micro instance). Check pricing before launch.
5. Create or select a key pair and download the private key securely. Do not upload it to GitHub.
6. Create a security group with:
   - SSH (TCP 22): My IP only
   - HTTP (TCP 80): 0.0.0.0/0, for public website access
7. Launch and note the instance's public IPv4 address.

## Connect to EC2
Use the browser-based EC2 Instance Connect option if available, or SSH from your terminal. For a downloaded key on Linux/macOS:

```bash
chmod 400 my-key.pem
ssh -i my-key.pem ec2-user@YOUR_PUBLIC_IP
```

Replace the key name and IP. Never share your private key.

## Install Apache and deploy the site
Run these commands after connecting to Amazon Linux 2023:

```bash
sudo dnf update -y
sudo dnf install -y httpd
sudo systemctl enable --now httpd
```

Upload `index.html` to the EC2 web directory using your preferred safe method, or create it directly:

```bash
sudo nano /var/www/html/index.html
```

Paste the HTML content from this repository's `index.html`, save and exit. Then open:

`http://YOUR_PUBLIC_IP`

## Security group rules
### Inbound
| Type | Protocol | Port | Source |
|---|---|---:|---|
| SSH | TCP | 22 | My IP (recommended) |
| HTTP | TCP | 80 | 0.0.0.0/0 (public site) |

Keep SSH restricted to your own IP. Do not use 0.0.0.0/0 for SSH unless a specific temporary need is understood and managed.

## Screenshots to add
Place screenshots in the `screenshots/` folder:
1. EC2 instance running
2. Security group inbound rules
3. Successful terminal/SSH session
4. Website open using the public IP
5. EC2 instance details
6. IAM group/policy screen (avoid screenshots containing secrets)

## Instance details template
Copy and fill in `instance-details-template.txt`. Never include credentials or private keys.

## Reflection
See `reflection.md` for sample answers. Update them to accurately describe your own experience.

## Cleanup
Stop or terminate your instance when you finish. Termination is the most definitive way to stop instance compute charges, but check for separately billed resources (such as storage, Elastic IPs, snapshots, or other services) and remove what you no longer need. Review AWS billing.

## Portfolio
- GitHub: add this folder to your repository and commit the files/screenshots.
- Live website: `http://YOUR_PUBLIC_IP` after deployment.
- LinkedIn: share a short post and link it in your submission.
