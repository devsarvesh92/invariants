# Purchase invariants

| Name | Rule | When it must hold | Kept by | Status |
|---|---|---|---|---|
| amount-above-zero | A purchase costs more than zero | Always | The `Purchase` object, and a CHECK in the database | Proposed |
| never-backdated | A purchase is posted on the day we record it, never on an earlier day | Always | `RecordPurchase` takes the date from the clock | Proposed |

**Why never-backdated matters:** a coffee bought on 31 December may only reach us on 2 January. It is posted on 2 January, so it belongs to January. If we could post it in December after the December statement was made, it would be missing from that statement. The rule [billed-once](../../statement/invariants/billed-once/rule.md) leans on this one.
