def clean_name(name):
    cleaned = " ".join(name.strip().split())
    return cleaned.title()


def clean_phone(phone):
    cleaned = "".join(phone.strip().split())
    if cleaned.startswith("+20"):
        cleaned = "0" + cleaned[3:]
    return cleaned


def clean_email(email):
    return "".join(email.strip().split())


def validate_record(phone, email):
    reasons = []

    if not phone.isdigit():
        reasons.append("Phone number contains non-digit characters.")

    if len(phone) != 11:
        reasons.append("Invalid phone number length.")

    if not phone.startswith(("010", "011", "012", "015")):
        reasons.append("Invalid phone number prefix.")

    if email.count("@") != 1:
        reasons.append("Invalid email address.")

    if not email.endswith((".com", ".eg")):
        reasons.append("Invalid email extension.")

    return reasons


def process_contacts(input_file, clean_file, rejected_file):
    valid_records = []
    rejected_records = []
    total_records = 0

    with open(input_file, "r", encoding="utf-8") as infile:
        for line in infile:
            line = line.strip()
            if not line:
                continue

            total_records += 1
            parts = line.split(";")
            raw_name = parts[0] if len(parts) > 0 else ""
            raw_phone = parts[1] if len(parts) > 1 else ""
            raw_email = parts[2] if len(parts) > 2 else ""

            name = clean_name(raw_name)
            phone = clean_phone(raw_phone)
            email = clean_email(raw_email)

            reasons = validate_record(phone, email)

            if not reasons:
                valid_records.append(f"{name};{phone};{email}")
            else:
                reason_text = " ".join(reasons)
                rejected_records.append(f"{name};{phone};{email} | {reason_text}")

    with open(clean_file, "w", encoding="utf-8") as outfile:
        for record in valid_records:
            outfile.write(record + "\n")

    with open(rejected_file, "w", encoding="utf-8") as rejfile:
        for record in rejected_records:
            rejfile.write(record + "\n")

    valid_count = len(valid_records)
    rejected_count = len(rejected_records)
    print(f"Total: {total_records} | Valid: {valid_count} | Rejected: {rejected_count}")


if __name__ == "__main__":
    process_contacts("contacts_raw.txt", "contacts_clean.txt", "rejected.txt")