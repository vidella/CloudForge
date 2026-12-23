# Copy these into GitHub repository variables (see docs/SETUP.md).
output "AWS_REGION" {
  value = var.aws_region
}

output "AWS_ROLE_ARN" {
  value = aws_iam_role.deploy.arn
}

output "ECR_REPOSITORY" {
  value = aws_ecr_repository.app.name
}

output "INSTANCE_ID" {
  value = aws_instance.lab.id
}

output "LOG_GROUP" {
  value = aws_cloudwatch_log_group.app.name
}

output "app_url" {
  value = "http://${aws_instance.lab.public_ip}"
}
