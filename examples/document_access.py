"""Offline teaching example; caller identity must come from trusted auth in a real app."""
from dataclasses import dataclass


@dataclass(frozen=True)
class Document:
    owner: str
    title: str
    body: str


DEMO_DOCUMENTS = {
    "doc-1": Document("anna", "Plan spotkania", "Wtorek, godzina 10.00."),
    "doc-2": Document("piotr", "Budżet demonstracyjny", "Dane syntetyczne."),
}


def get_document(documents, document_id, authenticated_user):
    """Return only an owner's document; use the same error for absent/forbidden IDs."""
    document = documents.get(document_id)
    if not authenticated_user or document is None or document.owner != authenticated_user:
        raise PermissionError("Document unavailable")
    return document


def document_preview(documents, document_id, authenticated_user):
    """New feature: return a title only after applying the existing access check."""
    document = get_document(documents, document_id, authenticated_user)
    return {"title": document.title}
