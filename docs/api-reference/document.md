# Document Management

`dotloop.document.DocumentClient`

- `client.document.list_documents(profile_id, loop_id, folder_id=None)` — List documents (prefer folder-scoped via `folder_id`).
- `client.document.get_document(profile_id, loop_id, document_id, folder_id=None)` — Get JSON document metadata by ID.
- `client.document.upload_document(profile_id, loop_id, file_content, filename, folder_id=None, description=None)` — Upload a document.
- `client.document.download_document(profile_id, loop_id, document_id, folder_id=None)` — Download document bytes.

Notes:

- `get_document()` is a metadata method and keeps the default JSON request/response flow.
- Dotloop metadata responses do not guarantee `data.downloadUrl`; some accounts return metadata without it.
- `download_document()` requests the document endpoint with `Accept: application/pdf` so Dotloop can return PDF bytes directly.
- If Dotloop returns JSON from the download endpoint and that JSON includes `data.downloadUrl`, the client follows that URL as a backward-compatible fallback.

Convenience helpers:
- `list_documents_in_folder`
- `get_document_in_folder`
- `upload_document_to_folder`
- `download_document_in_folder`
- `upload_document_from_file`
- `download_document_to_file`