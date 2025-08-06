import requests

# --- Configuración ---
ODOO_HOST = "http://localhost:8069/"  # Cambia por tu URL real
API_KEY = "e59494a84e4c4757b8eb3cffdaa18bbf91f24b82"          # Tu API Key

HEADERS = {
    "Content-Type": "application/json",
    "Authorization": f"Bearer {API_KEY}",
}

# --- 1. Buscar líneas de venta con habitaciones reservadas ---
order_line_payload = {
    "domain": [
        ["product_id", "=", 1],
        ["is_rental", "=", True],
        ["start_date", ">=", "2024-09-13"],
        ["return_date", "<=", "2024-09-16"]
    ],
    "fields": ["start_date", "return_date", "reserved_lot_ids"]
}
resp = requests.post(
    f"{ODOO_HOST}/json/2/sale.order.line/search_read",
    headers=HEADERS,
    json=order_line_payload
)
resp.raise_for_status()
reserved_order_lines = resp.json()
print("Líneas encontradas:", reserved_order_lines)

# --- 2. Extraer IDs de lotes reservados ---
reserved_lot_ids = set()
for line in reserved_order_lines:
    reserved_lot_ids.update(line.get("reserved_lot_ids", []))

print("IDs de habitaciones ocupadas:", reserved_lot_ids)

if reserved_lot_ids:
    lot_read_payload = {
        "ids": list(reserved_lot_ids),
        "fields": ["id", "name"]
    }
    resp = requests.post(
        f"{ODOO_HOST}/json/2/stock.lot/read",
        headers=HEADERS,
        json=lot_read_payload
    )
    resp.raise_for_status()
    unavailable_lots = resp.json()
    print("Habitaciones ocupadas:", unavailable_lots)
else:
    unavailable_lots = []
    print("No hay habitaciones ocupadas.")

# --- 4. Buscar el partner por nombre ---
partner_search_payload = {
    "domain": [["name", "=", "Abigail Peterson"]],
}
resp = requests.post(
    f"{ODOO_HOST}/json/2/res.partner/search",
    headers=HEADERS,
    json=partner_search_payload
)
resp.raise_for_status()
partner_ids = resp.json()

if not partner_ids:
    print("No se encontró el partner.")
    exit()

partner_id = partner_ids[0]
print("ID del partner:", partner_id)

# --- 5. Buscar todas las habitaciones (stock.lot) asignadas al partner ---
all_lots_payload = {
    "domain": [["partner_id", "=", partner_id]]
}
resp = requests.post(
    f"{ODOO_HOST}/json/2/stock.lot/search",
    headers=HEADERS,
    json=all_lots_payload
)
resp.raise_for_status()
all_lot_ids = resp.json()
print("Todas las habitaciones del partner:", all_lot_ids)

unavailable_ids = [lot["id"] for lot in unavailable_lots]
available_lots = list(set(all_lot_ids) - set(unavailable_ids))
print("Habitaciones disponibles:", available_lots)
