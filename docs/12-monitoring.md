# docs/12-monitoring.md

# Monitoring & Observability

---

# Introduction

Deployment is not the end of the software lifecycle.

Applications must be continuously monitored to ensure they remain healthy, responsive, and available.

Monitoring answers one important question:

> Is the application working correctly right now?

---

# What is Monitoring?

Monitoring is the process of collecting information about an application's health and performance.

Example

```
Application

↓

Collect Metrics

↓

Store Metrics

↓

Visualize

↓

Alert Engineers
```

---

# Why Monitoring?

Without monitoring

```
Server Crashes

↓

Nobody Notices

↓

Users Report Bug
```

With monitoring

```
Server Crashes

↓

Alert Generated

↓

Engineer Responds
```

Problems are detected immediately.

---

# Observability

Monitoring tells us

```
Something Failed
```

Observability explains

```
Why It Failed
```

Modern systems rely on

- Metrics
- Logs
- Traces

Together these provide complete visibility.

---

# Metrics

Metrics are numerical measurements.

Examples

```
CPU Usage

Memory Usage

Disk Usage

Requests Per Second

Response Time
```

Metrics are collected continuously.

---

# Logs

Logs record events.

Example

```
Application Started

Database Connected

Request Received

Error Occurred
```

Logs help engineers investigate failures.

---

# Log Levels

Common log levels

```
DEBUG

INFO

WARNING

ERROR

CRITICAL
```

Each level represents increasing severity.

---

# Health Checks

Applications expose endpoints such as

```
/health
```

Expected response

```json
{
  "status":"healthy"
}
```

Monitoring systems periodically call this endpoint.

---

# Docker Health Check

Our Dockerfile contains

```dockerfile
HEALTHCHECK
```

Docker automatically verifies the application.

Possible states

```
Starting

Healthy

Unhealthy
```

---

# Prometheus

Prometheus collects metrics from applications.

Architecture

```
Application

↓

Prometheus

↓

Database
```

Prometheus stores time-series metrics.

---

# Grafana

Grafana visualizes metrics.

Example dashboard

```
CPU

Memory

Response Time

Errors
```

Instead of reading numbers,

engineers view graphs.

---

# Alerting

Monitoring becomes useful when alerts are configured.

Examples

```
CPU > 90%

↓

Alert
```

```
Application Down

↓

Alert
```

```
Health Check Failed

↓

Alert
```

Notifications can be sent using

- Email
- Slack
- Microsoft Teams
- PagerDuty

---

# Uptime Monitoring

External monitoring services continuously check

```
http://server/health
```

If unavailable,

alerts are generated.

---

# Common Production Metrics

Infrastructure

- CPU
- RAM
- Disk

Application

- Request Count
- Response Time
- Errors

Database

- Connections
- Query Time
- Locks

Docker

- Container Status
- Restarts
- Health

---

# Monitoring Architecture

```
Users

↓

FastAPI

↓

Docker

↓

Prometheus

↓

Grafana

↓

Dashboard
```

---

# Logging Best Practices

Good logs should

- Include timestamps
- Include log level
- Include request IDs
- Avoid sensitive data

Bad logs

```
Something failed
```

Good logs

```
Database connection timeout after 30 seconds.
```

---

# Best Practices

- Monitor everything.
- Create meaningful alerts.
- Log useful information.
- Monitor health endpoints.
- Regularly review dashboards.

---

# Common Mistakes

- No monitoring
- Ignoring alerts
- Logging passwords
- Missing timestamps
- No health endpoint

---

# Future Improvements

As this project grows we plan to integrate

- Prometheus
- Grafana
- Loki
- Alertmanager
- CloudWatch
- Centralized Logging

---

# Summary

Monitoring ensures applications remain reliable after deployment. Combined with health checks, logging, and metrics collection, monitoring provides engineers with the visibility required to maintain production systems and respond quickly to failures.