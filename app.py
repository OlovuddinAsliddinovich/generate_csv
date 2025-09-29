import csv, string, random

def random_string(length=8):
    return "".join(random.choices(string.ascii_uppercase + string.digits, k=length))


def generate_csv(path, num_rows=100000, num_cols=5):
    with open(path, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)

        # Yozamiz header
        header = [f"Header{i}" for i in range(1, num_cols+1)]

        writer.writerow(header)

        # Satrlarni yozamiz

        for _ in range(num_rows):
            row = [random_string(6) for _ in range(num_cols)]
            writer.writerow(row)

if __name__ == "__main__":
    generate_csv("large.csv", num_rows=100000, num_cols=5)
    print("✅ Done!")