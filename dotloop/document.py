"""Document client for the Dotloop API wrapper."""

import io
from typing import Any, Dict, Optional, Union

import requests

from .base_client import BaseClient
from .exceptions import DotloopError


class DocumentClient(BaseClient):
    """Client for document API endpoints.

    Notes:
        Dotloop API v2 scopes documents under folders. While historical root
        document endpoints exist, many accounts return 404 for loop-root
        document paths. Prefer folder-scoped methods. The legacy methods in
        this client accept an optional `folder_id` to route to the correct
        folder-scoped endpoints when provided.
    """

    def list_documents(
        self, profile_id: int, loop_id: int, folder_id: Optional[int] = None
    ) -> Dict[str, Any]:
        """List documents in a loop.

        Args:
            profile_id: ID of the profile
            loop_id: ID of the loop
            folder_id: ID of the folder to list documents from. If provided,
                the folder-scoped API is used and is recommended.

        Returns:
            Dictionary containing list of documents with metadata

        Raises:
            DotloopError: If the API request fails
            NotFoundError: If the loop is not found

        Example:
            ```python
            documents = client.document.list_documents(profile_id=123, loop_id=456)
            for document in documents['data']:
                print(f"Document: {document['name']} (ID: {document['id']})")
            ```
        """
        if folder_id is not None:
            return self.get(
                f"/profile/{profile_id}/loop/{loop_id}/folder/{folder_id}/document"
            )

        # Legacy root listing (may 404 for many accounts)
        try:
            return self.get(f"/profile/{profile_id}/loop/{loop_id}/document")
        except Exception as exc:  # Keep behavior but improve guidance on 404
            from .exceptions import NotFoundError

            if isinstance(exc, NotFoundError):
                raise NotFoundError(
                    "Resource not found: Document listing at loop root returned 404. "
                    "Try using folder-scoped listing via folder_id or list_folders() first.",
                    status_code=exc.status_code,
                    response_data=exc.response_data,
                )
            raise  # pragma: no cover

    def get_document(
        self,
        profile_id: int,
        loop_id: int,
        document_id: int,
        folder_id: Optional[int] = None,
    ) -> Dict[str, Any]:
        """Retrieve an individual document by ID.

        Args:
            profile_id: ID of the profile
            loop_id: ID of the loop
            document_id: ID of the document to retrieve
            folder_id: ID of the folder the document resides in. If provided,
                the folder-scoped API is used and is recommended.

        Returns:
            Dictionary containing JSON document metadata. Some Dotloop
            responses include `data.downloadUrl`, but it is not guaranteed.
            Use `download_document()` to fetch document bytes.

        Raises:
            DotloopError: If the API request fails
            NotFoundError: If the document is not found

        Example:
            ```python
            document = client.document.get_document(
                profile_id=123,
                loop_id=456,
                document_id=789
            )
            print(f"Document: {document['data']['name']}")
            print(f"MIME type: {document['data'].get('mimeType')}")
            ```
        """
        if folder_id is not None:
            return self.get(
                f"/profile/{profile_id}/loop/{loop_id}/folder/{folder_id}/document/{document_id}"
            )
        return self.get(f"/profile/{profile_id}/loop/{loop_id}/document/{document_id}")

    def list_documents_in_folder(
        self, profile_id: int, loop_id: int, folder_id: int
    ) -> Dict[str, Any]:
        """List all documents in a specific folder.

        Args:
            profile_id: ID of the profile
            loop_id: ID of the loop
            folder_id: ID of the folder

        Returns:
            Dictionary containing list of documents with metadata

        Raises:
            DotloopError: If the API request fails
            NotFoundError: If the folder is not found

        Example:
            ```python
            documents = client.document.list_documents_in_folder(
                profile_id=123, loop_id=456, folder_id=789
            )
            ```
        """
        return self.list_documents(
            profile_id=profile_id, loop_id=loop_id, folder_id=folder_id
        )

    def get_document_in_folder(
        self, profile_id: int, loop_id: int, folder_id: int, document_id: int
    ) -> Dict[str, Any]:
        """Retrieve a document by ID within a specific folder.

        Args:
            profile_id: ID of the profile
            loop_id: ID of the loop
            folder_id: ID of the folder
            document_id: ID of the document to retrieve

        Returns:
            Dictionary containing JSON document metadata for the document in the
            specified folder. Some Dotloop responses include
            `data.downloadUrl`, but it is not guaranteed.

        Raises:
            DotloopError: If the API request fails
            NotFoundError: If the document is not found

        Example:
            ```python
            document = client.document.get_document_in_folder(
                profile_id=123, loop_id=456, folder_id=789, document_id=111
            )
            ```
        """
        return self.get_document(
            profile_id=profile_id,
            loop_id=loop_id,
            document_id=document_id,
            folder_id=folder_id,
        )

    def upload_document(
        self,
        profile_id: int,
        loop_id: int,
        file_content: Union[bytes, io.IOBase],
        filename: str,
        folder_id: Optional[int] = None,
        description: Optional[str] = None,
    ) -> Dict[str, Any]:
        """Upload a document to a loop.

        Args:
            profile_id: ID of the profile
            loop_id: ID of the loop
            file_content: File content as bytes or file-like object
            filename: Name of the file
            folder_id: ID of the folder to upload to (optional)
            description: Description of the document (optional)

        Returns:
            Dictionary containing uploaded document information

        Raises:
            DotloopError: If the API request fails
            ValidationError: If parameters are invalid

        Example:
            ```python
            # Upload from file
            with open("contract.pdf", "rb") as f:
                document = client.document.upload_document(
                    profile_id=123,
                    loop_id=456,
                    file_content=f.read(),
                    filename="contract.pdf",
                    description="Purchase contract"
                )

            # Upload to specific folder
            document = client.document.upload_document(
                profile_id=123,
                loop_id=456,
                file_content=file_bytes,
                filename="inspection_report.pdf",
                folder_id=789,
                description="Home inspection report"
            )
            ```
        """
        import requests

        # Build URL (prefer folder-scoped when folder_id provided)
        if folder_id is not None:
            url = self._build_url(
                f"/profile/{profile_id}/loop/{loop_id}/folder/{folder_id}/document"
            )
        else:
            url = self._build_url(f"/profile/{profile_id}/loop/{loop_id}/document")

        # Prepare headers (exclude Content-Type for multipart)
        headers = {
            "Authorization": f"Bearer {self._api_key}",
            "Accept": "application/json",
        }

        # Prepare form data
        files = {"file": (filename, file_content)}
        data = {}
        if description is not None:
            data["description"] = description

        try:
            response = requests.post(
                url, files=files, data=data, headers=headers, timeout=self._timeout
            )
            return self._handle_response(response)
        except requests.RequestException as e:
            from .exceptions import DotloopError

            raise DotloopError(f"Request failed: {str(e)}")

    def upload_document_to_folder(
        self,
        profile_id: int,
        loop_id: int,
        folder_id: int,
        file_content: Union[bytes, io.IOBase],
        filename: str,
        description: Optional[str] = None,
    ) -> Dict[str, Any]:
        """Upload a document to a specific folder in a loop.

        Args:
            profile_id: ID of the profile
            loop_id: ID of the loop
            folder_id: ID of the folder to upload to
            file_content: File content as bytes or file-like object
            filename: Name of the file
            description: Description of the document (optional)

        Returns:
            Dictionary containing uploaded document information

        Raises:
            DotloopError: If the API request fails
            ValidationError: If parameters are invalid

        Example:
            ```python
            document = client.document.upload_document_to_folder(
                profile_id=123,
                loop_id=456,
                folder_id=789,
                file_content=file_bytes,
                filename="inspection_report.pdf",
            )
            ```
        """
        return self.upload_document(
            profile_id=profile_id,
            loop_id=loop_id,
            file_content=file_content,
            filename=filename,
            folder_id=folder_id,
            description=description,
        )

    def upload_document_from_file(
        self,
        profile_id: int,
        loop_id: int,
        file_path: str,
        folder_id: Optional[int] = None,
        description: Optional[str] = None,
        filename: Optional[str] = None,
    ) -> Dict[str, Any]:
        """Upload a document from a file path.

        Args:
            profile_id: ID of the profile
            loop_id: ID of the loop
            file_path: Path to the file to upload
            folder_id: ID of the folder to upload to (optional)
            description: Description of the document (optional)
            filename: Custom filename (optional, defaults to file basename)

        Returns:
            Dictionary containing uploaded document information

        Raises:
            DotloopError: If the API request fails
            FileNotFoundError: If the file doesn't exist
            ValidationError: If parameters are invalid

        Example:
            ```python
            document = client.document.upload_document_from_file(
                profile_id=123,
                loop_id=456,
                file_path="/path/to/contract.pdf",
                description="Purchase contract"
            )
            ```
        """
        import os

        if not os.path.exists(file_path):
            raise FileNotFoundError(f"File not found: {file_path}")

        if filename is None:
            filename = os.path.basename(file_path)

        with open(file_path, "rb") as f:
            return self.upload_document(
                profile_id=profile_id,
                loop_id=loop_id,
                file_content=f,
                filename=filename,
                folder_id=folder_id,
                description=description,
            )

    def _parse_json_download_response(
        self, response: requests.Response
    ) -> Optional[Dict[str, Any]]:
        """Parse a JSON-shaped download response when present.

        Args:
            response: HTTP response returned by the document download endpoint

        Returns:
            Parsed JSON dictionary when the response looks like JSON, otherwise
            `None`
        """
        content_type = response.headers.get("Content-Type", "")
        response_body = response.content.lstrip()
        looks_like_json = "json" in content_type.lower() or response_body.startswith(
            (b"{", b"[")
        )

        if not looks_like_json:
            return None

        try:
            response_data: Any = response.json()
        except ValueError:
            return None

        if isinstance(response_data, dict):
            return response_data

        return None

    def _download_document_from_url(self, download_url: str) -> bytes:
        """Download document bytes from a fallback URL.

        Args:
            download_url: Absolute or relative download URL

        Returns:
            Document content as bytes

        Raises:
            DotloopError: If the download request fails
        """
        is_absolute_url = download_url.startswith(("http://", "https://"))
        response = self._get_raw_response(
            endpoint_or_url=download_url,
            headers={"Accept": "application/pdf"},
            absolute_url=is_absolute_url,
        )
        return response.content

    def download_document(
        self,
        profile_id: int,
        loop_id: int,
        document_id: int,
        folder_id: Optional[int] = None,
    ) -> bytes:
        """Download a document's content.

        Args:
            profile_id: ID of the profile
            loop_id: ID of the loop
            document_id: ID of the document to download
            folder_id: ID of the folder the document resides in. If provided,
                the folder-scoped document endpoint is used.

        Returns:
            Document content as bytes

        Raises:
            DotloopError: If the API request fails
            NotFoundError: If the document is not found

        Notes:
            This method requests the document endpoint with
            `Accept: application/pdf` so Dotloop can return the PDF bytes
            directly. If Dotloop returns JSON instead and that JSON includes
            `data.downloadUrl`, the client follows that URL as a backward-
            compatible fallback.

        Example:
            ```python
            # Download document bytes directly from the document endpoint
            content = client.document.download_document(
                profile_id=123,
                loop_id=456,
                document_id=789
            )

            # Save to file
            with open("downloaded_document.pdf", "wb") as f:
                f.write(content)
            ```
        """
        if folder_id is not None:
            endpoint = (
                f"/profile/{profile_id}/loop/{loop_id}/folder/{folder_id}"
                f"/document/{document_id}"
            )
        else:
            endpoint = f"/profile/{profile_id}/loop/{loop_id}/document/{document_id}"

        response = self._get_raw_response(
            endpoint_or_url=endpoint,
            headers={"Accept": "application/pdf"},
        )
        json_response = self._parse_json_download_response(response)

        if json_response is None:
            return response.content

        data = json_response.get("data", {})
        if isinstance(data, dict):
            download_url = data.get("downloadUrl")
            if isinstance(download_url, str) and download_url:
                return self._download_document_from_url(download_url)

        raise DotloopError(
            "Document download response did not include PDF bytes or a "
            "downloadUrl fallback."
        )

    def download_document_in_folder(
        self,
        profile_id: int,
        loop_id: int,
        folder_id: int,
        document_id: int,
    ) -> bytes:
        """Download a document that lives in a specific folder.

        Args:
            profile_id: ID of the profile
            loop_id: ID of the loop
            folder_id: ID of the folder the document resides in
            document_id: ID of the document to download

        Returns:
            Document content as bytes

        Raises:
            DotloopError: If the API request fails
            NotFoundError: If the document is not found
        """
        return self.download_document(
            profile_id=profile_id,
            loop_id=loop_id,
            document_id=document_id,
            folder_id=folder_id,
        )

    def download_document_to_file(
        self,
        profile_id: int,
        loop_id: int,
        document_id: int,
        file_path: str,
        folder_id: Optional[int] = None,
    ) -> None:
        """Download a document and save it to a file.

        Args:
            profile_id: ID of the profile
            loop_id: ID of the loop
            document_id: ID of the document to download
            file_path: Path where to save the downloaded file
            folder_id: ID of the folder the document resides in (optional)

        Raises:
            DotloopError: If the API request fails
            NotFoundError: If the document is not found

        Notes:
            This helper uses `download_document()` internally, so it follows
            the same PDF-first download behavior and JSON `downloadUrl`
            fallback.

        Example:
            ```python
            client.document.download_document_to_file(
                profile_id=123,
                loop_id=456,
                document_id=789,
                file_path="/path/to/save/document.pdf"
            )
            ```
        """
        content = self.download_document(
            profile_id=profile_id,
            loop_id=loop_id,
            document_id=document_id,
            folder_id=folder_id,
        )

        with open(file_path, "wb") as f:
            f.write(content)

    def resolve_owner_profile_id(self, profile_id: int, loop_id: int) -> int:
        """Resolve the owner profile ID for a loop if provided by the API.

        Some loops require the owner's profileId when accessing folders/documents.
        This helper fetches the loop and returns `ownerProfileId` if present,
        otherwise falls back to the provided `profile_id`.

        Args:
            profile_id: Known profile ID context
            loop_id: Loop ID

        Returns:
            The resolved owner profile ID to use for folder/document access

        Raises:
            DotloopError: If the loop fetch fails
        """
        loop_info = self.get(f"/profile/{profile_id}/loop/{loop_id}")
        owner_id = loop_info.get("data", {}).get("ownerProfileId")
        return int(owner_id) if owner_id is not None else int(profile_id)
