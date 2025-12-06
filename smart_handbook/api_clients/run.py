import sys

# Импорт предполагает, что скрипт запускается из той же папки
try:
    from wikipedia_client import get_summary, get_full_article, get_article_url
except ImportError:
    print("Ошибка импорта: Убедитесь, что запускаете скрипт из папки api_clients/")
    sys.exit(1)


def main():
    print("=== ЗАПУСК ТЕСТОВ WIKIPEDIA CLIENT ===\n")

    # Тестовые данные
    valid_term = "Python"
    missing_term = "Абракадабра123xyz"
    lang = "ru"

    # 1. Тест get_summary
    print(f"[TEST 1] get_summary('{valid_term}')")
    try:
        summary = get_summary(valid_term, lang=lang, chars=200)
        if summary:
            print(f"SUCCESS: Получено {len(summary)} символов.")
            print(f"Preview: {summary[:100]}...")
        else:
            print("FAIL: Вернулся None")
    except Exception as e:
        print(f"ERROR: {e}")
    print("-" * 20)

    # 2. Тест get_full_article
    print(f"[TEST 2] get_full_article('{valid_term}')")
    try:
        text = get_full_article(valid_term, lang=lang)
        if text and len(text) > 500:
            print(f"SUCCESS: Текст получен, длина {len(text)} символов.")
        else:
            print(f"FAIL: Текст слишком короткий или None. (Len: {len(text) if text else 0})")
    except Exception as e:
        print(f"ERROR: {e}")
    print("-" * 20)

    # 3. Тест get_article_url
    print(f"[TEST 3] get_article_url('{valid_term}')")
    try:
        url = get_article_url(valid_term, lang=lang)
        if url:
            print(f"SUCCESS: URL получен: {url}")
        else:
            print("FAIL: URL не найден")
    except Exception as e:
        print(f"ERROR: {e}")
    print("-" * 20)

    # 4. Тест несуществующей страницы
    print(f"[TEST 4] Несуществующая страница ('{missing_term}')")
    try:
        res = get_summary(missing_term)
        if res is None:
            print("SUCCESS: Вернулся None, как и ожидалось.")
        else:
            print(f"FAIL: Ожидался None, получено: {res}")
    except Exception as e:
        print(f"ERROR: Неожиданное исключение: {e}")
    print("-" * 20)


if __name__ == "__main__":
    main()
