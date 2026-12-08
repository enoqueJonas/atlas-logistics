# Warehouse Service (WHS)
Own warehouse, locations, inventory, transfers and discrepancies. Initial synthetic hubs ATL-MZ-MPM-001 Maputo, ATL-ZA-JNB-001 Johannesburg, ATL-SZ-MBZ-001 Mbabane.
## WHS-01 Warehouse
CRUD, suspend/deactivate, capacity/statistics. id/code/name/country/province/city/address/type/contact email/phone/timezone/status/timestamps. Types DISTRIBUTION_CENTRE, TRANSIT_HUB, LOCAL_DEPOT, CUSTOMS_FACILITY. ACTIVE/SUSPENDED/INACTIVE. No deactivation with inventory or unresolved dispatch; suspension restricts new inbound, not investigation.
## WHS-02 Storage
Start simple location, evolve warehouse→zone→rack→bin. Zones INBOUND/STANDARD/FRAGILE/CUSTOMS_HOLD/DAMAGED/OUTBOUND/RETURNS. Unique warehouse location code; max positive kg, cm³, package count; status. All three capacity limits enforced; compatible handling, active location; occupied locations not deleted. Derived utilisation, no conflicting duplicate counts. Geometric packing excluded.
## WHS-03 Reception
Scan tracking number, verify package/expected warehouse, inspect. Record id, package reference, warehouse, received_at/by, measured weight, condition GOOD/DAMAGED/OPENED/WET/UNKNOWN, type INITIAL_RECEPTION/TRANSFER_RECEPTION/RETURN_RECEPTION, notes/external reference. One active inventory record; duplicate arrival prevented; damage quarantine, unexpected packages physically accounted through exception. Initially HTTP lookup then event projection. Reception and inventory movement durable and atomic.
## WHS-04/05 Inventory and allocation
Current inventory + append-only movement history: RECEIVED/STORED/RELOCATED/PICKED/DISPATCHED/QUARANTINED/RELEASED/RETURNED; package, source/destination, time, actor, reason. Move and history atomic. Allocation verifies location warehouse, active inventory, compatibility, all three limits; conflicts rejected. Concurrent last-slot test 20 requests exactly one success. Automatic selection later.
## WHS-06 Transfers
id, transfer number, origin/destination (different), packages (multiple shipments possible), transport reference, scheduled departure/estimated arrival, actual times, status/actor. DRAFT→READY_FOR_DISPATCH→IN_TRANSIT→RECEIVING→COMPLETED or COMPLETED_WITH_DISCREPANCIES. Only packages physically present and not blocked, one active transfer per package, dispatch closes available inventory but preserves custody. Reconcile at destination. No deleting dispatched transfer. Export manifest via Integration.
## WHS-07 Discrepancies
MISSING_PACKAGE, UNEXPECTED_PACKAGE, DUPLICATE_SCAN, DAMAGED_PACKAGE, WEIGHT_MISMATCH, WRONG_WAREHOUSE, LOCATION_MISMATCH. OPEN→UNDER_INVESTIGATION→RESOLVED with actor/time/reason. Compare references not counts; tolerance defined in later issue. Preserve evidence; replay safe.
## WHS-08 Reporting
Inventory by warehouse/zone, capacity, daily movements, discrepancies, ageing, transfers, operator activity. Start Python aggregation, measure and refactor to ORM/SQL, cache only with measured value.