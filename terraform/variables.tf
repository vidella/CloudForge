variable "aws_region" {
  description = "AWS region for the lab."
  type        = string
  default     = "us-east-1"
}

variable "project_name" {
  description = "Prefix for resource names."
  type        = string
  default     = "cloudops-lab"
}

variable "instance_type" {
  description = "EC2 instance size."
  type        = string
  default     = "t3.micro"
}

variable "allowed_http_cidr" {
  description = "Who may reach the app on port 80, for example your own IP as 203.0.113.10/32."
  type        = string

  validation {
    condition     = can(cidrhost(var.allowed_http_cidr, 0))
    error_message = "allowed_http_cidr must be a valid CIDR block."
  }
}

variable "github_subject_prefix" {
  description = "Your repo's OIDC subject prefix, for example repo:you@123/cloudops-lab@456 (see docs/SETUP.md)."
  type        = string

  validation {
    condition     = startswith(var.github_subject_prefix, "repo:") && !strcontains(var.github_subject_prefix, "*")
    error_message = "Use the exact prefix starting with repo: and no wildcards."
  }
}

variable "create_oidc_provider" {
  description = "Set false if this AWS account already has the GitHub OIDC provider."
  type        = bool
  default     = true
}
