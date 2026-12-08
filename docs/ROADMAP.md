# Curriculum
Identifiers M00–M20 are curriculum milestones, not necessarily native GitHub milestone objects. Detailed issues are created just in time, beginning with ATLAS-001–012. Complete prerequisites before starting; milestones may interleave when justified.
| Milestone | Work and progression | Exit evidence |
|---|---|---|
| M00 Foundations | Django project/app, reproducible dependencies, environment settings, PostgreSQL, health, CI | Clean clone runs and tests |
| M01 Django/REST | Individual then corporate customer create/read/list/update/deactivate/reactivate, manual validation then serializers | Customer CRUD and business rules tested |
| M02 DRF | APIView, GenericAPIView, mixins/generics, ViewSets/routers/custom actions, pagination/filtering, OpenAPI/Swagger, errors | Same contracts, regression tests |
| M03 Shipments | Addresses/snapshots, quotation arithmetic, packages, draft/confirm/cancel, tracking | Local shipment journey |
| M04 PostgreSQL | Seed data, nested listing N+1, select/prefetch, SQL joins/aggregates, EXPLAIN, indexes, transactions, concurrent identifiers | Query counts and correctness evidence |
| M05 Warehouse | Separate DB, warehouse/location CRUD, HTTP package lookup, reception, allocation, movements, transfers | Domestic transfer recorded |
| M06 Delivery | Drivers/vehicles, collection, assignment, custody, delivery attempts, synchronous tracking | Domestic end-to-end V1 |
| M07 Serving/networking | Docker/Compose, DNS/private ports, Gunicorn, NGINX, replicas, 502/504, TLS | Reproducible proxy/network experiments |
| M08 Browser | Minimal tracking client, cross-origin fetch, preflight, allowed origins, credentials, CSRF vs CORS, same-origin proxy | Browser tests |
| M09 Kong | Services/routes, path rewriting, upstreams, rate limits, CORS, internal route exclusion | Gateway routing and failure tests |
| M10 Keycloak | Realm/clients, JWT validation, issuer/audience, RBAC/object permissions, client credentials, PKCE, expiry/rotation | Authentication and access tests |
| M11 Graylog | Python logging, structured logs, correlation middleware, ingestion from services/proxies, search | Cross-service incident diagnosis |
| M12 RabbitMQ | AMQP directly, exchanges/queues/bindings, competing consumers, ack/redelivery, persistence/confirms, shipment/warehouse/delivery events, Celery and Beat | Asynchronous domestic journey and failure evidence |
| M13 SOAP | Integration Service, partner/declaration, XML/namespaces/XSD, BorderGate SOAP provider/WSDL, manual HTTP then client library, faults/uncertain outcome | Customs submission and status |
| M14 Files | CSV manifests, FTP manual then Python, import validation, checksums/dedup, interrupted transfers, scheduled polling, SFTP host keys, adapter migration, disable FTP | International end-to-end V2 |
| M15 Integrity | Race tests, capacity/scheduling constraints, API and consumer idempotency, ordering, outbox, retries/DLQ, handover reconciliation, compensation | No duplicate effects; recovered failures |
| M16 Redis | Baseline tracking, cache-aside/TTL/invalidation/stampede, PostgreSQL OTP then Redis evaluation, atomic consumption/failure | Measured cache value and safe temporary state |
| M17 Storage/webhooks | Multipart uploads, local storage failure across replicas, object storage/access, webhook subscription/HMAC/replay/retry | Secure proof and partner notifications |
| M18 Performance | Seed large data, Locust, SQL profiling, streaming/bulk files, workers/replicas/pooling, endurance | Reproducible before/after benchmarks |
| M19 Operations | Metrics, dashboards/traces, queue backlog, alerts, readiness/liveness, shutdown, circuit breakers, failure drills | Incident and recovery evidence |
| M20 Hardening | Secure images, scanning, secrets, backup/restore/PITR, staged deployment/smoke/rollback | V3 readiness checklist |
V1 gate: complete domestic shipment from creation through collection, warehouse transfer and delivery. Isolated only until secured.
V2 gate: authenticated international flow via Kong with SOAP clearance, SFTP, RabbitMQ and Graylog.
V3 gate: all NFR acceptance evidence, documented limits, staging deployment and rollback. No claim of real commercial suitability.
Optional after core: Kubernetes, clusters, custom gateway plugins, advanced identity federation, multi-region DR, infrastructure as code. Early CI, tests and baseline security apply throughout. Basic containers may be used for PostgreSQL earlier. Introduce critical correctness fixes when needed, not only M15.
