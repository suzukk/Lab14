import csv
import sys
import re

# CSV файлын нэрийг командын мөрөөс авна
filename = sys.argv[1]

# Алдаануудыг хадгалах жагсаалт
errors = []

# Давхардсан email шалгахад ашиглана
emails = set()

# CSV файлыг нээж уншина
with open(filename, "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    rows = list(reader)

    # 1. Мөрийн тоо шалгах
    if len(rows) != 20:
        errors.append(f"Мөрийн тоо {len(rows)} байна. 20 байх ёстой.")

    # Бүх хэрэглэгчийн мөрийг шалгах
    for row_number, row in enumerate(rows, start=2):

        # 2. Хоосон талбар шалгах
        for field in ["name", "email", "age", "country", "role"]:
            if not row[field] or row[field].strip() == "":
                errors.append(
                    f"Мөр {row_number}: {field} хоосон байна."
                )

        # 3. Email шалгах
        email = row["email"].strip()

        if email:
            if not re.match(r"^[^@\s]+@[^@\s]+\.[^@\s]+$", email):
                errors.append(
                    f"Мөр {row_number}: {email} — email формат буруу."
                )

            # 4. Email давхардал шалгах
            if email in emails:
                errors.append(
                    f"Мөр {row_number}: {email} — давхардсан email."
                )
            else:
                emails.add(email)

        # 5. Нас шалгах
        age = row["age"].strip()

        if age:
            try:
                age = int(age)

                if age <= 0 or age >= 120:
                    errors.append(
                        f"Мөр {row_number}: age={age} — мужаас гадуур."
                    )

            except ValueError:
                errors.append(
                    f"Мөр {row_number}: age тоон утга биш."
                )

# Үр дүн хэвлэх
print(f"Шалгасан файл: {filename}")
print(f"Нийт өгөгдлийн мөр: {len(rows)}")

if errors:
    print(f"\nНийт {len(errors)} асуудал илэрлээ:")

    for error in errors:
        print(error)
else:
    print("Алдаа илрээгүй. Өгөгдөл цэвэр байна.")
