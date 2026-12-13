from django.contrib import messages
from django.shortcuts import redirect, render

from glossary.models import Term, Topic
from glossary.validation import validate_term_submission, validate_topic_name

GLOSSARY_TITLE = "Справочник по Python"
GLOSSARY_DESCRIPTION = (
    "Краткий учебный словарь базовых терминов языка Python: темы, "
    "определения и добавление новых записей."
)


def home(request):
    return render(
        request,
        "glossary/home.html",
        {
            "title": GLOSSARY_TITLE,
            "description": GLOSSARY_DESCRIPTION,
        },
    )


def terms_list(request):
    terms = Term.objects.all()
    return render(
        request,
        "glossary/terms_list.html",
        {"terms": terms},
    )


def resolve_topic(topic_id_raw):
    """Возвращает (тема, ошибка) для значения topic_id из формы."""
    try:
        topic_id = int(topic_id_raw)
    except (TypeError, ValueError):
        return None, "Выберите тему из списка."

    if topic_id <= 0:
        return None, "Выберите тему из списка."

    topic = Topic.objects.filter(pk=topic_id).first()
    if topic is None:
        return None, "Выбранная тема не найдена. Обновите страницу и попробуйте снова."

    return topic, None


def add_topic(request):
    name_value = ""
    errors = []

    if request.method == "POST":
        name_raw = request.POST.get("name", "")
        errors, name = validate_topic_name(name_raw)
        if not errors:
            Topic.objects.create(name=name)
            messages.success(request, "Тема добавлена.")
            return redirect("add_term")

        name_value = name_raw

    return render(
        request,
        "glossary/add_topic.html",
        {
            "errors": errors,
            "name_value": name_value,
        },
    )


def add_term(request):
    topics = Topic.objects.all()
    term_value = ""
    definition_value = ""
    selected_topic_id = None
    errors = []

    if request.method == "POST":
        term_raw = request.POST.get("term", "")
        definition_raw = request.POST.get("definition", "")
        topic_id_raw = request.POST.get("topic_id", "")

        errors, term, definition = validate_term_submission(term_raw, definition_raw)
        topic, topic_error = resolve_topic(topic_id_raw)
        if topic_error:
            errors.append(topic_error)

        if not errors:
            Term.objects.create(term=term, definition=definition, topic=topic)
            messages.success(request, "Термин добавлен.")
            return redirect("terms_list")

        term_value = term_raw
        definition_value = definition_raw
        if topic_id_raw.isdigit():
            selected_topic_id = int(topic_id_raw)

    return render(
        request,
        "glossary/add_term.html",
        {
            "topics": topics,
            "errors": errors,
            "term_value": term_value,
            "definition_value": definition_value,
            "selected_topic_id": selected_topic_id,
        },
    )


def stats(request):
    topic_rows = [
        {"name": topic.name, "term_count": topic.terms.count()}
        for topic in Topic.objects.all()
    ]

    return render(
        request,
        "glossary/stats.html",
        {
            "topic_count": len(topic_rows),
            "term_count": Term.objects.count(),
            "topic_rows": topic_rows,
        },
    )
