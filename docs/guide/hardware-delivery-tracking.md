# Hardware Delivery Tracking

Structured tracking from Purchase Order (PO) issuance through physical receiving, inspection, and staging ensures that rack-and-stack schedules are not blocked by missing optics, power cords, rails, or DOA hardware.

## End-to-End Workflow

1. **Order & Vendor Confirmation**
   - Record PO number, vendor quote/SO, target site, and requested delivery date.
   - Capture Advance Shipping Notices (ASN), carrier, and tracking numbers as soon as available.
2. **Site & Logistics Readiness**
   - Confirm loading dock hours, liftgate/pallet-jack requirements, freight elevator dimensions, and security/escort access.
   - Verify secure storage/staging room capacity before shipment arrival.
3. **Receiving & Physical Inspection**
   - Count cartons against the packing slip; photograph any external box damage before signing.
   - Unbox and verify chassis, power supplies, fan trays, rack-mount kits/rails, optics, and power cords against the BOM.
4. **Asset & CMDB Intake**
   - Scan/record serial numbers, MAC addresses, part numbers, and asset tags.
   - Update CMDB, IPAM/OOB inventory, and support/smart-net entitlement records.
5. **Staging, Burn-In & RMA Handling**
   - Power on in staging (where applicable) to verify POST, firmware/OS version, and license activation.
   - Immediately open a vendor RMA for any DOA, damaged, or missing component and log the replacement tracking number.

## Recommended Tracking Fields

| Field | Purpose |
| :--- | :--- |
| `Asset_ID / Hostname` | Target logical name from LLD |
| `Site / Room / Rack` | Final installation location |
| `Vendor / Model / SKU` | Hardware & BOM verification |
| `PO_Number / Tracking` | Procurement & carrier visibility |
| `Expected_Date / Received_Date` | Schedule variance tracking |
| `Serial_Number / Asset_Tag` | CMDB & warranty/RMA reference |
| `BOM_Complete (Y/N)` | Confirms rails, PSUs, optics, cords |
| `Staging_Status` | Pending / In-Progress / Passed / RMA |

## Escalation Triggers

- **Carrier delay > 48 hours** within 10 business days of scheduled rack-and-stack.
- **Partial shipment** missing critical accessories (rails, PSUs, transceivers, console cables).
- **Physical damage or DOA** discovered during receiving or staging.

## Handover Gate to Rack & Stack

Hardware is cleared for physical installation only when:
- [ ] All BOM items for the target rack/device are physically verified on site.
- [ ] Serial numbers and asset tags are logged in the CMDB/tracker.
- [ ] Staging/burn-in checks (if required) have passed with no open RMAs.
