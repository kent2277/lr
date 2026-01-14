def describe_person(name: str, age: int = 30) -> None:
    return f"Имя: {name}, Возраст: {age} лет"
print(describe_person("Рома"))