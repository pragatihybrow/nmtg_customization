import frappe
from frappe.utils import cstr, cint

SYNC_FIELDS = [
    "name1",
    "designation",
    "email_id",
    "contact_no",
    "whatsapp_no",
    "custom_contact_ref",
    "primary_contact",
]
FLAG = "in_address_lead_contact_sync"


def _differs(row, data):
    for f in SYNC_FIELDS:
        if f == "primary_contact":
            if cint(row.get(f)) != cint(data.get(f)):
                return True
        elif cstr(row.get(f)) != cstr(data.get(f)):
            return True
    return False


def _save_with_flag(doc):
    setattr(frappe.flags, FLAG, True)
    try:
        doc.flags.ignore_permissions = True
        doc.save(ignore_permissions=True)
    finally:
        setattr(frappe.flags, FLAG, False)


# ---------------------------------------------------------------- Address

def address_validate(doc, method=None):
    """Make sure every contact row on the address has a sync key."""
    for row in doc.get("custom_contact_person") or []:
        if not row.sync_key:
            row.sync_key = frappe.generate_hash(length=10)


def address_on_update(doc, method=None):
    """Address -> Lead: push contact rows to Lead.custom_contact_info."""
    if getattr(frappe.flags, FLAG, False):
        return

    rows = doc.get("custom_contact_person") or []
    if not rows:
        return

    lead_names = {l.link_name for l in doc.get("links") or [] if l.link_doctype == "Lead"}

    for lead_name in lead_names:
        if not frappe.db.exists("Lead", lead_name):
            continue

        lead = frappe.get_doc("Lead", lead_name)
        existing = {
            r.sync_key: r
            for r in lead.get("custom_contact_info") or []
            if r.sync_key and r.address == doc.name
        }
        changed = False

        for row in rows:
            data = {f: row.get(f) for f in SYNC_FIELDS}
            target = existing.get(row.sync_key)

            if target:
                if _differs(target, data):
                    target.update(data)
                    changed = True
            else:
                lead.append(
                    "custom_contact_info",
                    {**data, "address": doc.name, "sync_key": row.sync_key},
                )
                changed = True

        if changed:
            _save_with_flag(lead)


# ------------------------------------------------------------------- Lead

def lead_validate(doc, method=None):
    """Make sure lead rows that reference an address have a sync key."""
    for row in doc.get("custom_contact_info") or []:
        if row.address and not row.sync_key:
            row.sync_key = frappe.generate_hash(length=10)


def lead_on_update(doc, method=None):
    """Lead -> Address: push rows that have an address reference."""
    if getattr(frappe.flags, FLAG, False):
        return

    by_address = {}
    for row in doc.get("custom_contact_info") or []:
        if row.address:
            by_address.setdefault(row.address, []).append(row)

    for address_name, lead_rows in by_address.items():
        if not frappe.db.exists("Address", address_name):
            continue

        address = frappe.get_doc("Address", address_name)
        existing = {
            r.sync_key: r
            for r in address.get("custom_contact_person") or []
            if r.sync_key
        }
        changed = False

        for row in lead_rows:
            data = {f: row.get(f) for f in SYNC_FIELDS}
            target = existing.get(row.sync_key)

            if target:
                if _differs(target, data):
                    target.update(data)
                    changed = True
            else:
                address.append(
                    "custom_contact_person",
                    {**data, "sync_key": row.sync_key},
                )
                changed = True

        if changed:
            _save_with_flag(address)