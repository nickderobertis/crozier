

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GoogleCloudContentwarehouseV1InitializeProjectRequestDocumentCreatorDefaultRole(enum.StrEnum):
    """
    Optional. The default role for the person who create a document.
    """

    DOCUMENT_CREATOR_DEFAULT_ROLE_UNSPECIFIED = "DOCUMENT_CREATOR_DEFAULT_ROLE_UNSPECIFIED"
    DOCUMENT_ADMIN = "DOCUMENT_ADMIN"
    DOCUMENT_EDITOR = "DOCUMENT_EDITOR"
    DOCUMENT_VIEWER = "DOCUMENT_VIEWER"

    def visit(
        self,
        document_creator_default_role_unspecified: typing.Callable[[], T_Result],
        document_admin: typing.Callable[[], T_Result],
        document_editor: typing.Callable[[], T_Result],
        document_viewer: typing.Callable[[], T_Result],
    ) -> T_Result:
        if (
            self
            is GoogleCloudContentwarehouseV1InitializeProjectRequestDocumentCreatorDefaultRole.DOCUMENT_CREATOR_DEFAULT_ROLE_UNSPECIFIED
        ):
            return document_creator_default_role_unspecified()
        if self is GoogleCloudContentwarehouseV1InitializeProjectRequestDocumentCreatorDefaultRole.DOCUMENT_ADMIN:
            return document_admin()
        if self is GoogleCloudContentwarehouseV1InitializeProjectRequestDocumentCreatorDefaultRole.DOCUMENT_EDITOR:
            return document_editor()
        if self is GoogleCloudContentwarehouseV1InitializeProjectRequestDocumentCreatorDefaultRole.DOCUMENT_VIEWER:
            return document_viewer()
