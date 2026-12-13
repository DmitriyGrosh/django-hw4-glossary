import pytest

from glossary.validation import validate_term_submission


def test_valid_term_and_definition_pass_validation():
    errors, term, definition = validate_term_submission(
        "  Переменная  ", "  Именованная область памяти.  "
    )

    assert errors == []
    assert term == "Переменная"
    assert definition == "Именованная область памяти."


def test_empty_term_and_definition_are_rejected():
    errors, _, _ = validate_term_submission("", "Определение термина")
    assert errors

    errors, _, _ = validate_term_submission("Термин", "   ")
    assert errors


def test_topic_create_page_returns_form(client):
    response = client.get("/topics/add/")

    assert response.status_code == 200
    assert b"<form" in response.content
