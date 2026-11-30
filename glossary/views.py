from django.shortcuts import redirect, render

from glossary.storage import add_term as persist_term
from glossary.storage import read_terms
from glossary.validation import validate_term_submission

GLOSSARY_TITLE = "Справочник по Python"
GLOSSARY_DESCRIPTION = (
    "Краткий учебный словарь базовых терминов языка Python: определения, "
    "поиск по названию и добавление новых записей."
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
    query_folded = request.GET.get("q", "").strip().casefold()
    search_query = request.GET.get("q", "").strip()
    all_terms = read_terms()

    if query_folded:
        terms = [
            item for item in all_terms if query_folded in item["term"].casefold()
        ]
        no_results = len(terms) == 0
    else:
        terms = all_terms
        no_results = False

    return render(
        request,
        "glossary/terms_list.html",
        {
            "terms": terms,
            "search_query": search_query,
            "no_results": no_results and bool(query_folded),
            "show_empty_list": not terms and not query_folded,
        },
    )


def add_term(request):
    term_value = ""
    definition_value = ""
    errors = []

    if request.method == "POST":
        term_raw = request.POST.get("term", "")
        definition_raw = request.POST.get("definition", "")
        errors, term_stripped, definition_stripped = validate_term_submission(
            term_raw, definition_raw
        )
        if not errors:
            persist_term(term_stripped, definition_stripped)
            return redirect("terms_list")

        term_value = term_raw
        definition_value = definition_raw

    return render(
        request,
        "glossary/add_term.html",
        {
            "errors": errors,
            "term_value": term_value,
            "definition_value": definition_value,
        },
        status=400 if errors and request.method == "POST" else 200,
    )


def stats(request):
    terms = read_terms()
    count = len(terms)
    if count == 0:
        average_words = 0.0
    else:
        total_words = sum(len(item["definition"].split()) for item in terms)
        average_words = round(total_words / count, 1)

    return render(
        request,
        "glossary/stats.html",
        {
            "term_count": count,
            "average_words": average_words,
        },
    )