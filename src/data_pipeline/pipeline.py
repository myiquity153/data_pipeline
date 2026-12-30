import csv

def run_pipeline(records):
    return [r for r in records if r is not None]

def job_margin(quote, materials, labor_hours, labor_rate=75, change_orders=0):
    cost = materials + labor_hours * labor_rate
    revenue = quote + change_orders
    profit = revenue - cost
    return {"revenue": revenue, "cost": cost, "profit": profit,
            "margin_pct": round(profit / revenue * 100, 1) if revenue else 0,
            "flag": "UNDERPRICED" if profit < 0 else "LOW" if revenue and profit/revenue < 0.2 else "OK"}

def process_csv(in_path, out_path):
    with open(in_path, newline="") as f, open(out_path, "w", newline="") as o:
        rows = list(csv.DictReader(f))
        fields = list(rows[0].keys()) + ["revenue","cost","profit","margin_pct","flag"] if rows else []
        w = csv.DictWriter(o, fieldnames=fields); w.writeheader()
        for r in rows:
            m = job_margin(float(r["quote"]), float(r["materials"]), float(r["labor_hours"]),
                           float(r.get("labor_rate") or 75), float(r.get("change_orders") or 0))
            w.writerow({**r, **m})
def clean_contacts(rows):
    seen, out = set(), []
    for r in rows:
        key = (r.get("email","").strip().lower() or r.get("phone","").strip())
        if not key or key in seen: continue
        seen.add(key)
        out.append({**r, "name": r.get("name","").strip().title(),
                    "town": r.get("town","").strip().title(),
                    "county": r.get("county","").strip().title()})
    return out
