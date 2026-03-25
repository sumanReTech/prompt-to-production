"""
UC-0A — Complaint Classifier
Starter file. Build this using the RICE → agents.md → skills.md → CRAFT workflow.
"""
import argparse
import csv
import os

def classify_complaint(row: dict) -> dict:
    """
    Classify a single complaint row.
    Returns: dict with keys: complaint_id, category, priority, reason, flag
    """
    # Defensive handling of input row
    description = (row.get('description') or row.get('Description') or "").strip()
    desc_lower = description.lower()
    cid = row.get('complaint_id') or row.get('ID') or "N/A"
    
    # RICE Enforcement: Taxonomy from README.md
    taxonomy = {
        "Pothole": ["pothole", "pit", "crater", "sinkhole"],
        "Flooding": ["flood", "waterlogging", "water overflow", "rain water", "submerged"],
        "Streetlight": ["streetlight", "street light", "lamp post", "no light", "darkness", "bulb"],
        "Waste": ["garbage", "waste", "trash", "litter", "dump", "stench", "smell", "bin", "refuse"],
        "Noise": ["noise", "loud", "sound", "music", "speaker", "construction noise"],
        "Road Damage": ["road broken", "asphalt", "pavement", "bumpy road", "crack", "surface"],
        "Heritage Damage": ["heritage", "monument", "statue", "historical", "archaeological", "old building"],
        "Heat Hazard": ["heat", "hot", "sunstroke", "dehydration", "sun heat", "exhaustion"],
        "Drain Blockage": ["drain", "sewage", "gutter", "blockage", "clog", "choke", "sewer"],
    }
    
    # RICE Enforcement: Priority keywords
    urgent_keywords = ["injury", "child", "school", "hospital", "ambulance", "fire", "hazard", "fell", "collapse"]
    
    category = "Other"
    cite_word = ""
    
    # Prioritize specific category matching
    for cat, keywords in taxonomy.items():
        for kw in keywords:
            if kw in desc_lower:
                category = cat
                cite_word = kw
                break
        if category != "Other":
            break
            
    # Determine Priority
    priority = "Standard"
    urgent_found = [kw for kw in urgent_keywords if kw in desc_lower]
    if urgent_found:
        priority = "Urgent"
        if not cite_word:
            cite_word = urgent_found[0]
    elif any(word in desc_lower for word in ["minor", "slight", "low"]):
        priority = "Low"

    # RICE Enforcement: Flag and Reason
    flag = ""
    if category == "Other" or not description:
        category = "Other"
        flag = "NEEDS_REVIEW"
        reason = f"Description '{description[:30]}...' is ambiguous; no specific taxonomy terms found."
    else:
        # Use cite_word for the reason as per enforcement rule 3
        reason = f"Classified as {category} because the description includes the word '{cite_word}'."

    return {
        "complaint_id": cid,
        "category": category,
        "priority": priority,
        "reason": reason,
        "flag": flag
    }


def batch_classify(input_path: str, output_path: str):
    """
    Read input CSV, classify each row, write results CSV.
    Must: flag nulls, not crash on bad rows, produce output even if some rows fail.
    """
    if not os.path.exists(input_path):
        print(f"Error: Input file {input_path} not found.")
        return

    results = []
    headers = ["complaint_id", "category", "priority", "reason", "flag"]
    
    try:
        with open(input_path, mode='r', encoding='utf-8') as fin:
            reader = csv.DictReader(fin)
            for row in reader:
                try:
                    # Guard against empty/bad rows
                    if not row or all(v is None for v in row.values()):
                        results.append({
                            "complaint_id": "NULL",
                            "category": "Other",
                            "priority": "Low",
                            "reason": "Null or empty row encountered.",
                            "flag": "NEEDS_REVIEW"
                        })
                        continue
                        
                    results.append(classify_complaint(row))
                except Exception as e:
                    results.append({
                        "complaint_id": "ERROR",
                        "category": "Other",
                        "priority": "Low",
                        "reason": f"Processing error: {str(e)}",
                        "flag": "NEEDS_REVIEW"
                    })

        with open(output_path, mode='w', encoding='utf-8', newline='') as fout:
            writer = csv.DictWriter(fout, fieldnames=headers)
            writer.writeheader()
            writer.writerows(results)
            
    except Exception as e:
        print(f"Critial batch error: {str(e)}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="UC-0A Complaint Classifier")
    parser.add_argument("--input",  required=True, help="Path to test_[city].csv")
    parser.add_argument("--output", required=True, help="Path to write results CSV")
    args = parser.parse_args()
    batch_classify(args.input, args.output)
    print(f"Done. Results written to {args.output}")
