import csv
import json
import random

FIRST_NAMES = [
    "Ivan", "Anna", "Dmitry", "Elena", "Sergei", "Maria",
    "Alexey", "Olga", "Nikita", "Tatiana", "Pavel", "Ekaterina",
    "Artyom", "Natalia", "Roman", "Irina", "Maxim", "Svetlana",
]

LAST_NAMES = [
    "Ivanov", "Smirnov", "Kuznetsov", "Popov", "Sokolov", "Lebedev",
    "Kozlov", "Novikov", "Morozov", "Petrov", "Volkov", "Solovyov",
    "Vasiliev", "Zaitsev", "Pavlov", "Semenov", "Golubev", "Vinogradov",
]

INTERESTS = [
    "music", "cinema", "reading", "travel", "gaming",
    "photography", "running", "cooking", "chess", "hiking",
    "programming", "cycling",
]


def generate_users(count: int = 350, seed: int = 42) -> list[dict]:
    rng = random.Random(seed)
    used_names = set()
    users = []

    for user_id in range(1, count + 1):
        for _ in range(50):
            full_name = f"{rng.choice(FIRST_NAMES)} {rng.choice(LAST_NAMES)}"
            if full_name not in used_names:
                used_names.add(full_name)
                break
        else:
            full_name = f"{rng.choice(FIRST_NAMES)} {rng.choice(LAST_NAMES)} #{user_id}"

        user_interests = rng.sample(INTERESTS, k=rng.randint(2, 4))
        users.append(
            {
                "id": user_id,
                "name": full_name,
                "interests": user_interests,
            }
        )

    return users


def save_files(users: list[dict], csv_path: str = "users.csv") -> None:
    with open(csv_path, "w", newline="", encoding="utf-8") as cf:
        writer = csv.writer(cf)
        writer.writerow(["id", "name", "interests"])
        for u in users:
            writer.writerow([u["id"], u["name"], "|".join(u["interests"])])


if __name__ == "__main__":
    data = generate_users(count=350, seed=42)
    save_files(data)
    print(f"Created {len(data)} user")