# Day 1: Amazon Ec2 Instance Connect & Linux Basics

## What I Did
Looked up the AWS Region CIDR IP prefix for the 'EC2_INSTANCE_CONNECT' service.
Configured an EC2 Security Group **inbound (ingress)** rule allowing SSH (Port 22) strictly from the EC2 Instance Connect CIDR range rather than '0.0.0.0/0'.
Connected to an Amazon Linux Instance via EC2 Instance Connect and ran system updates.

## Essential Linux Commands
'pwd' - Print current working directory
'ls -la' - List all files, hidden files, and permissions
'cd <directory>' - Change directory ('cd ..' moves up one level)
'sudo yum update -y' -Update all Amazon Linux packages with temporary superuser privileges without confirmation prompts
'exit' - Log out and close the terminal session 
