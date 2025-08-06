import requests

ODOO_HOST = "http://localhost:8069/"  # Cambia por tu URL real
API_KEY = "e59494a84e4c4757b8eb3cffdaa18bbf91f24b82"          # Tu API Key

HEADERS = {
    "Content-Type": "application/json",
    "Authorization": f"Bearer {API_KEY}",
}

partner_payload = {
    "vals_list": [
            {
                'name': 'Test Partner',
            }
        ]
}

resp = requests.post(
    f"{ODOO_HOST}/json/2/res.partner/create",
    headers=HEADERS,
    json=partner_payload
)
resp.raise_for_status()
partner_id = resp.json()
print(f"Partner creado con ID: {partner_id}")

order_payload ={
        "vals_list": [
        {
            "name": "test",
            "company_id": 1,
            "partner_id": partner_id[0],
            "date_order": "2024-09-13",
            "partner_invoice_id": partner_id[0],
            "partner_shipping_id": partner_id[0],
            "picking_policy": "one",
            "rental_start_date": "2024-09-13",
            "rental_return_date": "2024-09-16",
            "is_rental_order": True,
        }
    ]
}
resp = requests.post(
    f"{ODOO_HOST}/json/2/sale.order/create",
    headers=HEADERS,
    json=order_payload
)
resp.raise_for_status()
order_id = resp.json()

print(order_id[0])
print(f"Orden de venta creada con ID: {order_id}")

order_line_payload = {
    "vals_list": [
        {
            "order_id": order_id[0],
            "product_id": 1,
            'reserved_lot_ids': [1],
            "is_rental": True,
        }
    ]
}
resp = requests.post(
    f"{ODOO_HOST}/json/2/sale.order.line/create",
    headers=HEADERS,
    json=order_line_payload
)
resp.raise_for_status()
line_id = resp.json()

print(f"Línea de orden creada con ID: {line_id}")

resp = requests.post(
    f"{ODOO_HOST}/json/2/sale.order/action_confirm",
    headers=HEADERS,
    json={"ids": [order_id[0]]}
)
resp.raise_for_status()

print("Orden de venta confirmada.")
