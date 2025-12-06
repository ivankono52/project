import requests

# Константы для работы с Wikipedia API
BASE_URL_TEMPLATE = "https://{lang}.wikipedia.org/w/api.php"
HEADERS = {"User-Agent": "Mozilla/5.0"}
TIMEOUT = 7


def make_request(params, lang="ru"):
    """
    Внутренняя функция для выполнения GET‑запроса к Wikipedia API.

    Args:
        params (dict): Параметры запроса к API.
        lang (str): Язык Wikipedia.

    Returns:
        dict: JSON‑ответ от API.

    Raises:
        requests.exceptions.RequestException: При сетевых ошибках.
        ValueError: При ошибке парсинга JSON.
    """
    url = BASE_URL_TEMPLATE.format(lang=lang)

    # Обязательные параметры
    request_params = {
        "action": "query",
        "format": "json",
        "redirects": 1
    }
    request_params.update(params)

    try:
        response = requests.get(
            url=url,
            params=request_params,
            headers=HEADERS,
            timeout=TIMEOUT
        )
        response.raise_for_status()
        return response.json()

    except requests.exceptions.Timeout:
        raise requests.exceptions.RequestException(
            "Превышено время ожидания ответа от сервера Wikipedia."
        )
    except requests.exceptions.ConnectionError:
        raise requests.exceptions.RequestException(
            "Ошибка сети: не удалось подключиться к Wikipedia. Проверьте ваше интернет-соединение."
        )
    except requests.exceptions.HTTPError as e:
        # Код статуса берем из response, который вызвал ошибку
        raise requests.exceptions.RequestException(
            f"Ошибка HTTP от Wikipedia: {e}. Статус-код: {response.status_code}"
        )
    except requests.exceptions.RequestException as e:
        raise requests.exceptions.RequestException(
            f"Ошибка запроса к Wikipedia: {e}"
        )
    except ValueError as e:
        raise ValueError(
            f"Некорректный или неожиданный формат ответа от Wikipedia: {e}"
        )


def get_summary(term, lang="ru", chars=500):
    """
    Получает краткое содержание (вводную часть) статьи из Wikipedia.

    Args:
        term (str): Термин для поиска.
        lang (str): Язык Wikipedia.
        chars (int): Максимальное количество символов.

    Returns:
        str | None: Текст статьи или None, если не найдено.
    """
    params = {
        "prop": "extracts",
        "exintro": True,
        "explaintext": True,
        "exchars": chars,  # Ограничение символов на уровне API
        "titles": term
    }

    data = make_request(params, lang)

    # Логика парсинга согласно ТЗ
    if not data or "query" not in data:
        return None

    pages = data["query"].get("pages")
    if not pages:
        return None

    page_id = next(iter(pages))

    if page_id == "-1":
        return None

    page_data = pages[page_id]
    extract = page_data.get("extract")

    return extract if extract else None


def get_full_article(term, lang="ru"):
    """
    Получает полный текст статьи из Wikipedia.
    """
    params = {
        "prop": "extracts",
        "explaintext": True,
        # exintro не указываем, чтобы получить полный текст
        "titles": term
    }

    data = make_request(params, lang)

    if not data or "query" not in data:
        return None

    pages = data["query"].get("pages")
    if not pages:
        return None

    page_id = next(iter(pages))

    if page_id == "-1":
        return None

    page_data = pages[page_id]
    extract = page_data.get("extract")

    return extract if extract else None


def get_article_url(term, lang="ru"):
    """
    Получает прямую ссылку (URL) на статью Wikipedia.
    """
    params = {
        "prop": "info",
        "inprop": "url",
        "titles": term
    }

    data = make_request(params, lang)

    if not data or "query" not in data:
        return None

    pages = data["query"].get("pages")
    if not pages:
        return None

    page_id = next(iter(pages))

    if page_id == "-1":
        return None

    page_data = pages[page_id]
    full_url = page_data.get("fullurl")

    return full_url if full_url else None
