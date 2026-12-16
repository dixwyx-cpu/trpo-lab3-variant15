"""REST endpoint для подсчёта вхождений одной строки в другую (вариант 15)."""

from fastapi import FastAPI
from pydantic import BaseModel, Field


app = FastAPI(
    title="Подсчёт вхождений подстроки",
    version="1.0.0",
    description="Лабораторная работа № 3, вариант 15.",
)


class OccurrenceRequest(BaseModel):
    """Данные, которые клиент передаёт серверу."""

    text: str = Field(
        max_length=10_000,
        description="Исходная строка, в которой выполняется поиск.",
        examples=["abababa"],
    )
    pattern: str = Field(
        min_length=1,
        max_length=1_000,
        description="Непустая строка, количество вхождений которой нужно найти.",
        examples=["aba"],
    )


def count_occurrences(text: str, pattern: str) -> int:
    """Подсчитывает вхождения алгоритмом Кнута — Морриса — Пратта.

    Совпадения могут пересекаться: после найденного вхождения поиск
    продолжается с учётом префикс-функции, а не с конца совпадения.
    Сравнение точное и чувствительное к регистру.
    """
    if not pattern:
        raise ValueError("Строка для поиска не должна быть пустой")

    # Строим префикс-функцию для образца.
    prefix = [0] * len(pattern)
    matched = 0

    for index in range(1, len(pattern)):
        while matched > 0 and pattern[index] != pattern[matched]:
            matched = prefix[matched - 1]

        if pattern[index] == pattern[matched]:
            matched += 1

        prefix[index] = matched

    # Ищем образец в исходной строке; после совпадения сохраняем
    # длину наибольшего подходящего префикса, чтобы учитывать пересечения.
    count = 0
    matched = 0

    for char in text:
        while matched > 0 and char != pattern[matched]:
            matched = prefix[matched - 1]

        if char == pattern[matched]:
            matched += 1

        if matched == len(pattern):
            count += 1
            matched = prefix[matched - 1]

    return count


@app.post(
    "/api/v1/count-occurrences",
    summary="Подсчитать количество вхождений подстроки",
    description=(
        "Находит все точные вхождения поля pattern в поле text. "
        "Пересекающиеся вхождения учитываются."
    ),
)
def count_occurrences_endpoint(request: OccurrenceRequest) -> dict[str, int]:
    result = count_occurrences(request.text, request.pattern)
    print(f"Количество вхождений: {result}", flush=True)
    return {"count": result}
