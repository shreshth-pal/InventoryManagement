# Inventory Management

A small Python-based inventory manager for tracking stock across multiple warehouses. The project supports stock addition, removal, transfer between warehouses, low-stock alerts, and availability checks.

## Features

- Manage inventory across multiple warehouse locations
- Add and remove stock in a specific warehouse
- Transfer stock between warehouses safely
- Set low-stock alerts using listener callbacks
- Query warehouse availability for specific items and quantities
- Prevent negative inventory operations

## Repository Structure

- `Inventory_manager.py` - Main inventory manager coordinating warehouses
- `warehouse.py` - Warehouse class with thread-safe stock operations and alert handling
- `alert_config.py` - Low-stock alert configuration object
- `alert_listner.py` - Alert listener interface and example implementation
- `testcases.py` - Example usage and simple manual test functions
- `design_doc.txt` - Project requirements and design notes

## Usage

1. Create warehouse instances.
2. Initialize `Inventory` with available warehouses.
3. Use `addStock`, `removeStock`, `transferStock`, `getWarehousesWithAvailability`, and `setLowStockAlert`.

Example:

```python
from Inventory_manager import Inventory
from warehouse import Warehouse
from alert_listner import EmailListner

w1 = Warehouse("West-1")
e1 = Warehouse("East-1")
manager = Inventory([w1, e1])
listener = EmailListner()

manager.addStock("West-1", "MAGGI", 5)
manager.removeStock("West-1", "MAGGI", 2)
manager.transferStock("West-1", "East-1", "MAGGI", 1)
manager.setLowStockAlert("West-1", "MAGGI", 10, listener)
```

## Running the sample script

Run the `testcases.py` script to execute sample inventory operations:

```bash
python testcases.py
```

## Notes

- `Warehouse` uses `threading.RLock` to keep stock operations thread-safe.
- Alerts are triggered when inventory falls below a configured threshold.
- The project is structured for easy extension and testing.
 