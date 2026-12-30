

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EnterpriseTopazSidekickCommonDocumentDriveDocumentMetadataScope(enum.StrEnum):
    """
    ACL scope of the document which identifies the sharing status of the doc (e.g., limited, shared with link, team drive, ...).
    """

    UNKNOWN_DOCUMENT_SCOPE = "UNKNOWN_DOCUMENT_SCOPE"
    LIMITED = "LIMITED"
    DASHER_DOMAIN_WITH_LINK = "DASHER_DOMAIN_WITH_LINK"
    DASHER_DOMAIN = "DASHER_DOMAIN"
    PUBLIC_WITH_LINK = "PUBLIC_WITH_LINK"
    PUBLIC = "PUBLIC"
    TEAM_DRIVE = "TEAM_DRIVE"

    def visit(
        self,
        unknown_document_scope: typing.Callable[[], T_Result],
        limited: typing.Callable[[], T_Result],
        dasher_domain_with_link: typing.Callable[[], T_Result],
        dasher_domain: typing.Callable[[], T_Result],
        public_with_link: typing.Callable[[], T_Result],
        public: typing.Callable[[], T_Result],
        team_drive: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is EnterpriseTopazSidekickCommonDocumentDriveDocumentMetadataScope.UNKNOWN_DOCUMENT_SCOPE:
            return unknown_document_scope()
        if self is EnterpriseTopazSidekickCommonDocumentDriveDocumentMetadataScope.LIMITED:
            return limited()
        if self is EnterpriseTopazSidekickCommonDocumentDriveDocumentMetadataScope.DASHER_DOMAIN_WITH_LINK:
            return dasher_domain_with_link()
        if self is EnterpriseTopazSidekickCommonDocumentDriveDocumentMetadataScope.DASHER_DOMAIN:
            return dasher_domain()
        if self is EnterpriseTopazSidekickCommonDocumentDriveDocumentMetadataScope.PUBLIC_WITH_LINK:
            return public_with_link()
        if self is EnterpriseTopazSidekickCommonDocumentDriveDocumentMetadataScope.PUBLIC:
            return public()
        if self is EnterpriseTopazSidekickCommonDocumentDriveDocumentMetadataScope.TEAM_DRIVE:
            return team_drive()
