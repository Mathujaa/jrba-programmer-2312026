| Function | Cause to explain | Correction | Testing evidence |
|---|---|---|---|
| `round_up_kg()` | Decimal truncation | `int()` → `math.ceil()` | 2.3 returned 2 instead of 3 |
| `chargeable_weight()` | Smaller weight selected | `min()` → `max()` | Expected 5 kg, received 2 kg |
| `parse_amount()` | Comma remained in amount | Remove commas | ValueError for `"Rs 1,250"` |
| `discount_percent()` | Boundary values excluded | `>` → `>=` | ₹5,000 and ₹20,000 failed |
| `add_line()` | Shared mutable default list | Initialize using `None` | Separate invoices shared entries |
| `invoice_total()` | First item skipped | Start iteration at index 0 | Expected subtotal 5500, received 2500 |