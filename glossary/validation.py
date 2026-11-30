TERM_MAX_LENGTH = 100
DEFINITION_MAX_LENGTH = 1000


def validate_term_submission(term_raw, definition_raw):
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