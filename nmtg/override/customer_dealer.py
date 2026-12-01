import frappe
from frappe import _

CHILD = "Dealer Customer CT"
PARENTFIELD = "custom_dealer_customer"


def _rows_for_customer(customer):
    return frappe.get_all(
        CHILD,
        filters={
            "parenttype": "Customer",
            "parentfield": PARENTFIELD,
            "dealer_customer": customer,
        },
        fields=["parent", "address"],
        order_by="modified desc",
    )


def validate_dealer_customers(doc, method=None):
    seen = set()
    for row in doc.get(PARENTFIELD) or []:
        if not row.dealer_customer:
            continue

        key = (row.dealer_customer, row.address or "")
        if key in seen:
            frappe.throw(
                _("Row #{0}: {1} with this address is added more than once.").format(
                    row.idx, row.dealer_customer
                )
            )
        seen.add(key)

        for other in _rows_for_customer(row.dealer_customer):
            if other.parent != doc.name and (other.address or "") == (row.address or ""):
                frappe.throw(
                    _("Row #{0}: {1} with this address is already mapped to dealer {2}.").format(
                        row.idx, row.dealer_customer, other.parent
                    )
                )

def _dealer_value(customer):
    parents = sorted({r.parent for r in _rows_for_customer(customer)})
    return ", ".join(parents) or None


def sync_custom_dealer(doc, method=None):
    current = {r.dealer_customer for r in (doc.get(PARENTFIELD) or []) if r.dealer_customer}

    before = doc.get_doc_before_save()
    previous = {
        r.dealer_customer
        for r in ((before.get(PARENTFIELD) if before else None) or [])
        if r.dealer_customer
    }

    for customer in current | previous:
        value = _dealer_value(customer)  # child rows are already saved at on_update
        existing = frappe.db.get_value("Customer", customer, "custom_dealer")

        if (existing or None) != value:
            frappe.db.set_value("Customer", customer, "custom_dealer", value)


@frappe.whitelist()
def get_dealer_for_customer(customer, address=None):
    result = {"dealer": None, "email": None}
    if not customer:
        return result

    rows = _rows_for_customer(customer)

    if rows:
        match = next((r for r in rows if address and r.address == address), None) \
            or next((r for r in rows if not r.address), None) 
        dealer = match.parent if match else None
    else:
        # customer is not in any dealer table -> legacy value
        dealer = frappe.db.get_value("Customer", customer, "custom_dealer")

    if dealer:
        result["dealer"] = dealer
        result["email"] = frappe.db.get_value("Customer", dealer, "email_id")

    return result


def backfill_custom_dealer():
    for name in frappe.get_all("Customer", pluck="name"):
        doc = frappe.get_doc("Customer", name)
        if doc.get(PARENTFIELD):
            sync_custom_dealer(doc)
    frappe.db.commit()