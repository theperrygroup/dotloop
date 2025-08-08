# Document Management

`dotloop.document.DocumentClient`

- `client.document.list_documents(profile_id, loop_id, folder_id=None)` — List documents (prefer folder-scoped via `folder_id`).
- `client.document.get_document(profile_id, loop_id, document_id, folder_id=None)` — Get document by ID.
- `client.document.upload_document(profile_id, loop_id, file_content, filename, folder_id=None, description=None)` — Upload a document.
- `client.document.download_document(profile_id, loop_id, document_id, folder_id=None)` — Download document bytes.

Convenience helpers:
- `list_documents_in_folder`
- `get_document_in_folder`
- `upload_document_to_folder`
- `download_document_in_folder`
- `upload_document_from_file`
- `download_document_to_file`