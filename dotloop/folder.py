"""Folder client for the Dotloop API wrapper."""

from typing import Any, Dict, Optional

from .base_client import BaseClient


class FolderClient(BaseClient):
    """Client for folder API endpoints."""

    @staticmethod
    def _build_folder_query_params(
        include_documents: Optional[bool] = None,
        include_archived: Optional[bool] = None,
    ) -> Optional[Dict[str, str]]:
        """Build optional query parameters for folder endpoints.

        Args:
            include_documents: Whether to include folder documents
            include_archived: Whether to include archived folders

        Returns:
            Dictionary of query parameters, or `None` when no optional
            parameters were requested
        """
        params: Dict[str, str] = {}

        if include_documents is not None:
            params["include_documents"] = "true" if include_documents else "false"

        if include_archived is not None:
            params["include_archived"] = "true" if include_archived else "false"

        return params or None

    def list_folders(
        self,
        profile_id: int,
        loop_id: int,
        include_documents: Optional[bool] = None,
        include_archived: Optional[bool] = None,
    ) -> Dict[str, Any]:
        """List all folders in a loop.

        Args:
            profile_id: ID of the profile
            loop_id: ID of the loop
            include_documents: Whether to include folder documents in the
                response. The query parameter is only sent when explicitly set.
            include_archived: Whether to include archived folders in the
                response. The query parameter is only sent when explicitly set.

        Returns:
            Dictionary containing list of folders with metadata

        Raises:
            DotloopError: If the API request fails
            NotFoundError: If the loop is not found

        Example:
            ```python
            folders = client.folder.list_folders(
                profile_id=123,
                loop_id=456,
                include_documents=True,
            )
            for folder in folders['data']:
                print(f"Folder: {folder['name']} (ID: {folder['id']})")
            ```
        """
        params = self._build_folder_query_params(
            include_documents=include_documents,
            include_archived=include_archived,
        )
        return self.get(f"/profile/{profile_id}/loop/{loop_id}/folder", params=params)

    def get_folder(
        self,
        profile_id: int,
        loop_id: int,
        folder_id: int,
        include_documents: Optional[bool] = None,
        include_archived: Optional[bool] = None,
    ) -> Dict[str, Any]:
        """Retrieve an individual folder by ID.

        Args:
            profile_id: ID of the profile
            loop_id: ID of the loop
            folder_id: ID of the folder to retrieve
            include_documents: Whether to include folder documents in the
                response. The query parameter is only sent when explicitly set.
            include_archived: Whether to include archived folders in the
                response. The query parameter is only sent when explicitly set.

        Returns:
            Dictionary containing folder information

        Raises:
            DotloopError: If the API request fails
            NotFoundError: If the folder is not found

        Example:
            ```python
            folder = client.folder.get_folder(
                profile_id=123,
                loop_id=456,
                folder_id=789,
                include_documents=True,
            )
            print(f"Folder: {folder['data']['name']}")
            ```
        """
        params = self._build_folder_query_params(
            include_documents=include_documents,
            include_archived=include_archived,
        )
        return self.get(
            f"/profile/{profile_id}/loop/{loop_id}/folder/{folder_id}",
            params=params,
        )

    def create_folder(
        self,
        profile_id: int,
        loop_id: int,
        name: str,
    ) -> Dict[str, Any]:
        """Create a new folder in a loop.

        Args:
            profile_id: ID of the profile
            loop_id: ID of the loop
            name: Name of the folder

        Returns:
            Dictionary containing created folder information

        Raises:
            DotloopError: If the API request fails
            ValidationError: If parameters are invalid

        Example:
            ```python
            folder = client.folder.create_folder(
                profile_id=123,
                loop_id=456,
                name="Inspection Documents"
            )
            print(f"Created folder: {folder['data']['name']}")
            ```
        """
        data: Dict[str, Any] = {"name": name}
        return self.post(f"/profile/{profile_id}/loop/{loop_id}/folder", data=data)

    def update_folder(
        self,
        profile_id: int,
        loop_id: int,
        folder_id: int,
        name: str,
    ) -> Dict[str, Any]:
        """Update an existing folder by ID.

        Args:
            profile_id: ID of the profile
            loop_id: ID of the loop
            folder_id: ID of the folder to update
            name: New name for the folder

        Returns:
            Dictionary containing updated folder information

        Raises:
            DotloopError: If the API request fails
            NotFoundError: If the folder is not found
            ValidationError: If parameters are invalid

        Example:
            ```python
            folder = client.folder.update_folder(
                profile_id=123,
                loop_id=456,
                folder_id=789,
                name="Updated Folder Name"
            )
            ```
        """
        data: Dict[str, Any] = {"name": name}
        return self.patch(
            f"/profile/{profile_id}/loop/{loop_id}/folder/{folder_id}", data=data
        )
