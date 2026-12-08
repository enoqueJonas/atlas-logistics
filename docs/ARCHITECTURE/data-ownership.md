# Data ownership
| Owner | Authoritative data |
|---|---|
| Shipment | Customer, address, pricing, quotation, shipment, package shipping details, aggregate tracking |
| Warehouse | Warehouse, zones/locations, inventory, movements, transfers, discrepancies |
| Delivery | Driver, vehicle, requests, assignment, attempt, custody, evidence |
| Integration | Partner, declaration, manifest, external file/event/attempt, webhook |
| Keycloak | Authentication identity and configured roles |
No cross-service database access. Separate logical DBs and roles, initially one PostgreSQL server. Local references/snapshots allowed via contracts, not remote foreign keys. Custody evidence and authoritative lifecycle distinction: see cross-service rules.