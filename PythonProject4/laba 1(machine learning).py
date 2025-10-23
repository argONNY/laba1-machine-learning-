# Лаба 1. Тема - 7(Анализ факторов владения автомобилем)
import csv
import random


def generate_data():
    data = []
    cities = ['Москва', 'Питер', 'Челябинск', 'Оренбург', 'Уфа']

    for i in range(100):
        age = random.randint(18, 70)
        income = random.randint(20000, 150000)
        city = random.choice(cities)
        family_size = random.randint(1, 5)

        # Тут вероятность владения автомобилем
        car_prob = (min(age, 60) / 60 * 0.3 +
                    min(income, 100000) / 100000 * 0.4 +
                    (1 if city in ['Москва', 'Питер'] else 0.5) * 0.2 +
                    min(family_size, 4) / 4 * 0.1)

        has_car = 1 if car_prob > 0.5 else 0

        data.append({
            'id': i + 1,
            'age': age,
            'income': income,
            'city': city,
            'family_size': family_size,
            'has_car': has_car
        })

    return data


def main():
    print("Анализ владения автомобилем")

    data = generate_data()

    # Статистика
    car_owners = sum(p['has_car'] for p in data)
    print(f"Всего опрошено: {len(data)}")
    print(f"Владеют автомобилем: {car_owners} ({car_owners / len(data) * 100:.1f}%)")

    with open('car_owners.csv', 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=data[0].keys())
        writer.writeheader()
        writer.writerows(data)

    print("Данные сохранены в car_owners.csv")
    print("\nПервые 5 записей:")
    for i in range(5):
        print(f"Возраст: {data[i]['age']}, Доход: {data[i]['income']}, Авто: {'да' if data[i]['has_car'] else 'нет'}")


if __name__ == "__main__":
    main()
