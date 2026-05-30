# Monitoring and Logging Setup

This document describes the monitoring and logging infrastructure for the Community Issue Reporting Platform.

## Overview

The platform uses a comprehensive monitoring stack:
- **Prometheus** for metrics collection
- **Grafana** for visualization and dashboards
- **Alertmanager** for alert routing and notifications
- **Structured JSON logging** for centralized log management
- **Exporters** for PostgreSQL, Redis, and system metrics

## Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                     Application Layer                        │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐                  │
│  │ Backend  │  │PostgreSQL│  │  Redis   │                  │
│  │   API    │  │          │  │          │                  │
│  └────┬─────┘  └────┬─────┘  └────┬─────┘                  │
│       │             │             │                          │
│       │ /metrics    │             │                          │
└───────┼─────────────┼─────────────┼──────────────────────────┘
        │             │             │
        │      ┌──────▼──────┐      │
        │      │  Postgres   │      │
        │      │  Exporter   │      │
        │      └──────┬──────┘      │
        │             │             │
        │      ┌──────▼──────┐      │
        │      │   Redis     │      │
        │      │  Exporter   │      │
        │      └──────┬──────┘      │
        │             │             │
        └─────────────┼─────────────┘
                      │
              ┌───────▼────────┐
              │  Prometheus    │
              │  (Metrics DB)  │
              └───────┬────────┘
                      │
              ┌───────▼────────┐
              │  Alertmanager  │
              │  (Alerts)      │
              └───────┬────────┘
                      │
              ┌───────▼────────┐
              │    Grafana     │
              │ (Visualization)│
              └────────────────┘
```

## Components

### 1. Prometheus

**Purpose:** Time-series database for metrics collection

**Configuration:** `monitoring/prometheus/prometheus.yml`

**Scrape Targets:**
- Backend API: `http://backend:8000/metrics`
- PostgreSQL Exporter: `http://postgres-exporter:9187`
- Redis Exporter: `http://redis-exporter:9121`
- Node Exporter: `http://node-exporter:9100`

**Access:** http://localhost:9090

**Key Features:**
- 15-second scrape interval
- Alert rule evaluation
- Data retention: 15 days (default)

### 2. Grafana

**Purpose:** Metrics visualization and dashboards

**Configuration:** `monitoring/grafana/provisioning/`

**Access:** http://localhost:3001
- Username: `admin`
- Password: `admin`

**Pre-configured Dashboards:**
1. **API Performance Dashboard**
   - Request rate by endpoint
   - Error rate
   - Response time (p95)
   - Active requests

2. **Business Metrics Dashboard**
   - Issues by status, category, severity
   - Issue creation rate
   - Average resolution time
   - SLA violations
   - Emergency issues
   - Spam/duplicate detection rates

3. **AI Model Performance Dashboard**
   - Model accuracy by category
   - Inference latency
   - Inference rate
   - Model error rate
   - Confidence score distribution
   - Manual corrections

### 3. Alertmanager

**Purpose:** Alert routing and notification management

**Configuration:** `monitoring/alertmanager/alertmanager.yml`

**Access:** http://localhost:9093

**Alert Routing:**
- **Critical alerts:** Immediate notification, 5-minute repeat
- **Warning alerts:** 1-hour repeat interval
- **Info alerts:** 24-hour digest

**Notification Channels:**
- Email (configured)
- Slack (template provided, needs webhook)
- PagerDuty (can be added)

### 4. Exporters

#### PostgreSQL Exporter
- **Port:** 9187
- **Metrics:** Connection pool, query performance, database size

#### Redis Exporter
- **Port:** 9121
- **Metrics:** Memory usage, command stats, key counts

#### Node Exporter
- **Port:** 9100
- **Metrics:** CPU, memory, disk, network

## Metrics

### HTTP Metrics
- `http_requests_total` - Total HTTP requests by method, endpoint, status
- `http_request_duration_seconds` - Request duration histogram
- `http_requests_in_progress` - Active requests gauge

### Business Metrics
- `issues_created_total` - Total issues created by category and severity
- `issues_by_status` - Current issues by status
- `issues_by_category` - Current issues by category
- `issues_by_severity` - Current issues by severity
- `issue_resolution_time_seconds` - Resolution time histogram
- `issues_duplicates_detected_total` - Duplicate detection counter
- `issues_spam_detected_total` - Spam detection counter
- `sla_violations_total` - SLA violation counter

### AI Model Metrics
- `ai_inference_total` - Total AI inferences by model type
- `ai_inference_errors_total` - AI inference errors
- `ai_inference_duration_seconds` - Inference duration histogram
- `ai_model_accuracy` - Model accuracy by category
- `ai_confidence_score` - Confidence score distribution
- `ai_low_confidence_predictions_total` - Low confidence predictions
- `ai_manual_corrections_total` - Manual corrections counter
- `ai_model_correction_samples` - Correction samples for retraining

### System Metrics
- `db_query_duration_seconds` - Database query duration
- `db_connections_active` - Active database connections
- `cache_hits_total` / `cache_misses_total` - Cache performance
- `celery_queue_length` - Task queue depth
- `celery_tasks_total` - Task execution counter

## Alerting Rules

### API Alerts
- **HighErrorRate:** Error rate > 5% for 5 minutes
- **SlowAPIResponse:** p95 response time > 2 seconds
- **HighRequestRate:** Request rate > 1000 req/s
- **APIServiceDown:** API service unavailable

### Database Alerts
- **DatabaseConnectionPoolExhausted:** Connection pool > 80%
- **SlowDatabaseQueries:** Average query time > 100ms
- **HighDatabaseDiskUsage:** Disk usage > 80%
- **DatabaseServiceDown:** Database unavailable

### AI Model Alerts
- **LowAIModelAccuracy:** Model accuracy < 80%
- **HighAIInferenceLatency:** p95 inference time > 5 seconds
- **HighAIModelErrorRate:** Error rate > 10%
- **HighLowConfidencePredictions:** Low confidence rate > 30%
- **ModelNeedsRetraining:** Correction samples >= 1000

### Business Alerts
- **HighUnassignedIssues:** Unassigned issues > 100
- **HighSLAViolations:** SLA violation rate increasing
- **EmergencyIssuesUnacknowledged:** Emergency issues not acknowledged for 15+ minutes
- **DepartmentCapacityExceeded:** Department over capacity

### System Alerts
- **HighCPUUsage:** CPU usage > 80%
- **HighMemoryUsage:** Memory usage > 85%
- **HighDiskUsage:** Disk usage > 85%
- **HighRedisMemoryUsage:** Redis memory > 80%
- **HighQueueDepth:** Queue depth > 1000

## Logging

### Structured JSON Logging

**Configuration:** `backend/core/logging_config.py`

**Log Format:**
```json
{
  "timestamp": "2024-02-15T10:30:45.123Z",
  "level": "INFO",
  "logger": "api.issues",
  "message": "Issue created successfully",
  "module": "issues",
  "function": "create_issue",
  "line": 123,
  "request_id": "abc-123-def",
  "user_id": "user-456",
  "issue_id": "issue-789",
  "category": "road",
  "severity": "high"
}
```

**Log Levels:**
- **DEBUG:** Detailed diagnostic information
- **INFO:** General informational messages
- **WARNING:** Warning messages for degraded functionality
- **ERROR:** Error messages for failures
- **CRITICAL:** Critical errors requiring immediate attention

**Request Tracing:**
- Each request gets a unique `request_id`
- Request ID is propagated through all log entries
- Request ID is returned in response headers: `X-Request-ID`

### Centralized Logging Options

#### Option 1: ELK Stack (Elasticsearch, Logstash, Kibana)

**Setup:**
1. Add ELK services to docker-compose.yml
2. Configure Logstash to parse JSON logs
3. Ship logs from containers to Logstash
4. Visualize in Kibana

**Docker Compose Addition:**
```yaml
elasticsearch:
  image: docker.elastic.co/elasticsearch/elasticsearch:8.11.0
  environment:
    - discovery.type=single-node
  ports:
    - "9200:9200"

logstash:
  image: docker.elastic.co/logstash/logstash:8.11.0
  volumes:
    - ./monitoring/logstash/logstash.conf:/usr/share/logstash/pipeline/logstash.conf
  depends_on:
    - elasticsearch

kibana:
  image: docker.elastic.co/kibana/kibana:8.11.0
  ports:
    - "5601:5601"
  depends_on:
    - elasticsearch
```

#### Option 2: Cloud Logging (AWS CloudWatch, GCP Cloud Logging)

**AWS CloudWatch:**
1. Install CloudWatch agent in containers
2. Configure log groups and streams
3. Set up log retention policies
4. Create CloudWatch Insights queries

**GCP Cloud Logging:**
1. Configure GCP logging driver in Docker
2. Set up log sinks and filters
3. Create log-based metrics
4. Set up log alerts

### Log Aggregation

**Current Setup:**
- Logs are written to stdout in JSON format
- Docker captures logs from containers
- Logs can be viewed with: `docker logs <container-name>`

**Production Setup:**
- Use log shipping agent (Fluentd, Filebeat)
- Ship to centralized logging service
- Set up log retention policies (30 days recommended)
- Create log-based alerts

## Usage

### Starting the Monitoring Stack

```bash
# Start all services including monitoring
docker-compose up -d

# Check service status
docker-compose ps

# View logs
docker-compose logs -f prometheus
docker-compose logs -f grafana
```

### Accessing Dashboards

1. **Prometheus:** http://localhost:9090
   - Query metrics
   - View targets and alerts
   - Check configuration

2. **Grafana:** http://localhost:3001
   - Login: admin/admin
   - View pre-configured dashboards
   - Create custom dashboards

3. **Alertmanager:** http://localhost:9093
   - View active alerts
   - Silence alerts
   - Check notification status

### Querying Metrics

**Prometheus Query Examples:**

```promql
# Request rate by endpoint
sum(rate(http_requests_total[5m])) by (endpoint)

# Error rate
sum(rate(http_requests_total{status=~"5.."}[5m])) / sum(rate(http_requests_total[5m]))

# p95 response time
histogram_quantile(0.95, sum(rate(http_request_duration_seconds_bucket[5m])) by (le, endpoint))

# Issues by status
issues_by_status

# AI model accuracy
ai_model_accuracy{category="road"}

# Database connection pool usage
pg_stat_database_numbackends / pg_settings_max_connections
```

### Viewing Logs

**Docker Logs:**
```bash
# View backend logs
docker-compose logs -f backend

# View logs with timestamps
docker-compose logs -f --timestamps backend

# View last 100 lines
docker-compose logs --tail=100 backend

# Filter logs by level (using jq)
docker-compose logs backend | jq 'select(.level=="ERROR")'
```

**Log Analysis:**
```bash
# Count errors by type
docker-compose logs backend | jq -r 'select(.level=="ERROR") | .error_type' | sort | uniq -c

# Find slow requests (> 1 second)
docker-compose logs backend | jq 'select(.duration_ms > 1000)'

# Track request by ID
docker-compose logs backend | jq 'select(.request_id=="abc-123-def")'
```

## Configuration

### Email Alerts

Edit `monitoring/alertmanager/alertmanager.yml`:

```yaml
global:
  smtp_smarthost: 'smtp.gmail.com:587'
  smtp_from: 'alerts@yourdomain.com'
  smtp_auth_username: 'alerts@yourdomain.com'
  smtp_auth_password: 'your-app-password'
```

### Slack Alerts

Add to `monitoring/alertmanager/alertmanager.yml`:

```yaml
receivers:
  - name: 'critical-alerts'
    slack_configs:
      - api_url: 'https://hooks.slack.com/services/YOUR/SLACK/WEBHOOK'
        channel: '#critical-alerts'
        title: 'CRITICAL: {{ .GroupLabels.alertname }}'
        text: '{{ .CommonAnnotations.summary }}'
```

### Custom Dashboards

1. Access Grafana at http://localhost:3001
2. Click "+" → "Dashboard"
3. Add panels with Prometheus queries
4. Save dashboard
5. Export JSON and save to `monitoring/grafana/provisioning/dashboards/json/`

### Alert Thresholds

Edit alert rules in `monitoring/prometheus/alerts/*.yml`:

```yaml
- alert: HighErrorRate
  expr: |
    (sum(rate(http_requests_total{status=~"5.."}[5m])) / sum(rate(http_requests_total[5m]))) > 0.05
  for: 5m
  labels:
    severity: critical
```

## Best Practices

### Metrics
1. Use labels for dimensions (endpoint, category, severity)
2. Keep cardinality low (avoid user IDs in labels)
3. Use histograms for latency metrics
4. Use counters for events
5. Use gauges for current values

### Logging
1. Use structured JSON format
2. Include request ID for tracing
3. Log at appropriate levels
4. Include context in log messages
5. Don't log sensitive data (passwords, tokens)

### Alerts
1. Alert on symptoms, not causes
2. Make alerts actionable
3. Include context in alert messages
4. Set appropriate thresholds
5. Use inhibition rules to reduce noise

### Dashboards
1. Group related metrics
2. Use consistent time ranges
3. Add threshold lines
4. Include descriptions
5. Create role-specific dashboards

## Troubleshooting

### Prometheus Not Scraping Targets

```bash
# Check Prometheus targets
curl http://localhost:9090/api/v1/targets

# Check backend metrics endpoint
curl http://localhost:8000/metrics

# View Prometheus logs
docker-compose logs prometheus
```

### Grafana Dashboard Not Loading

```bash
# Check Grafana logs
docker-compose logs grafana

# Verify datasource connection
curl http://localhost:3001/api/datasources

# Check provisioning
docker-compose exec grafana ls -la /etc/grafana/provisioning/
```

### Alerts Not Firing

```bash
# Check alert rules
curl http://localhost:9090/api/v1/rules

# Check Alertmanager status
curl http://localhost:9093/api/v1/status

# View Alertmanager logs
docker-compose logs alertmanager
```

### High Memory Usage

```bash
# Check Prometheus memory
docker stats community-issues-prometheus

# Reduce retention period in prometheus.yml
--storage.tsdb.retention.time=7d

# Reduce scrape frequency
scrape_interval: 30s
```

## Maintenance

### Data Retention

**Prometheus:**
- Default: 15 days
- Configure: `--storage.tsdb.retention.time=30d`
- Disk usage: ~1-2GB per day

**Grafana:**
- Dashboards: Persistent in volume
- Backup: Export dashboard JSON

**Logs:**
- Docker logs: Rotate with log driver
- Centralized logs: 30-day retention recommended

### Backup

```bash
# Backup Prometheus data
docker-compose exec prometheus tar czf /prometheus/backup.tar.gz /prometheus/data

# Backup Grafana dashboards
docker-compose exec grafana tar czf /var/lib/grafana/backup.tar.gz /var/lib/grafana

# Copy backups to host
docker cp community-issues-prometheus:/prometheus/backup.tar.gz ./backups/
docker cp community-issues-grafana:/var/lib/grafana/backup.tar.gz ./backups/
```

### Updates

```bash
# Update monitoring stack
docker-compose pull prometheus grafana alertmanager

# Restart services
docker-compose up -d prometheus grafana alertmanager
```

## Production Deployment

### Kubernetes

For production Kubernetes deployment:

1. Use Prometheus Operator
2. Deploy Grafana with persistent storage
3. Configure Alertmanager with HA
4. Use service monitors for auto-discovery
5. Set up ingress for dashboards

### Cloud Services

**AWS:**
- Amazon Managed Prometheus
- Amazon Managed Grafana
- CloudWatch for logs

**GCP:**
- Google Cloud Monitoring
- Cloud Logging
- Managed Prometheus

**Azure:**
- Azure Monitor
- Application Insights
- Log Analytics

## Support

For issues or questions:
1. Check Prometheus/Grafana documentation
2. Review alert rules and thresholds
3. Examine logs for errors
4. Contact platform team

## References

- [Prometheus Documentation](https://prometheus.io/docs/)
- [Grafana Documentation](https://grafana.com/docs/)
- [Alertmanager Documentation](https://prometheus.io/docs/alerting/latest/alertmanager/)
- [Prometheus Best Practices](https://prometheus.io/docs/practices/)
