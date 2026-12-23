# CloudWatch

Terraform creates:

- a log group (`/cloudops-lab/app`, 7-day retention) that receives the container's JSON logs
- an alarm on failed EC2 status checks (it has no notification action yet)

Query errors in Logs Insights:

```text
fields @timestamp, method, path, status
| filter status >= 400
| sort @timestamp desc
```

Next improvement: add an SNS email action to the alarm, then trigger a test and record what happened.
