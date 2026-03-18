# Sale Custom Module

This is a custom Odoo module. It adds a **Create PO** button on the Sales Order form. When you click the button, it creates a Purchase Order with the same products and quantities.

## Features

### Core: Create PO Button
There is a "Create PO" button on the Sales Order form header. When you click it:
- It creates a Purchase Order with all products and quantities from the Sales Order
- The unit price in the Purchase Order is 0 (because purchase price is different from sale price)
- It opens the new Purchase Order automatically
- If a Purchase Order already exists, it just opens that one (no duplicate)

### Bonus: Smart Buttons
- **Sales Order → Purchase Order**: After creating a PO, a smart button shows on the Sales Order. Click it to go to the Purchase Order
- **Purchase Order → Sales Order**: A smart button also shows on the Purchase Order. Click it to go back to the Sales Order

## Implementation Details

### Module Structure
```
sale_custom/
├── __manifest__.py
├── __init__.py
├── models/
│   ├── __init__.py
│   ├── sale_order.py       # Create PO logic + purchase_order_id field
│   └── purchase_order.py   # sale_order_id field + SO navigation
└── views/
    ├── sale_order_views.xml      # Create PO button + PO smart button
    └── purchase_order_views.xml  # SO smart button
```

### Design Decisions

**1. Why I used Many2one field instead of `origin` string**

I store the link between SO and PO as a `Many2one` field, not as the `origin` text field. Reasons:
- It uses ID, so it still works even if the document name changes
- I can use `res_id` directly for the smart button without extra queries
- It follows Odoo's standard way of linking records

**2. No duplicate Purchase Orders**

Before creating a new PO, the button checks if one already exists. So even if you click the button many times, it only creates one PO.

## Installation

```bash
./odoo-bin -d <database> -i sale_custom
```

> **Dependencies**: `sale`, `purchase`

## Usage

1. Open or create a Sales Order
2. Add some products
3. Click the **Create PO** button
4. A Purchase Order is created and opens automatically
5. Use the smart buttons to move between the SO and PO
