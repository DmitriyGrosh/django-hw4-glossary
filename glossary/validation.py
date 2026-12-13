TOPIC_NAME_MAX_LENGTH = 80
TERM_MAX_LENGTH = 100
DEFINITION_MAX_LENGTH = 1000


def validate_topic_name(name_raw):
    """Проверяет название темы и возвращает (ошибки, значение без пробелов)."""
    name = (name_raw or "").strip()
    errors = []

    if not name:
        errors.append("Укажите название темы: поле не может быть пустым.")
    elif len(name) > TOPIC_NAME_MAX_LENGTH:
        errors.append(
            f"Название темы не должно превышать {TOPIC_NAME_MAX_LENGTH} символов "
            f"(сейчас {len(name)})."
        )

    return errors, name


def validate_term_submission(term_raw, definition_raw):
    """Проверяет термин и определение, возвращает (ошибки, term, definition)."""
    term = (term_raw or "").strip()
    definition = (definition_raw or "").strip()
    errors = []

    if not term:
        errors.append("Укажите термин: поле не может быть пустым.")
    elif len(term) > TERM_MAX_LENGTH:
        errors.append(
            f"Термин не должен превышать {TERM_MAX_LENGTH} символов "
            f"(сейчас {len(term)})."
        )

    if not definition:
        errors.append("Укажите определение: поле не может быть пустым.")
    elif len(definition) > DEFINITION_MAX_LENGTH:
        errors.append(
            f"Определение не должно превышать {DEFINITION_MAX_LENGTH} символов "
            f"(сейчас {len(definition)})."
        )

    return errors, term, definition
