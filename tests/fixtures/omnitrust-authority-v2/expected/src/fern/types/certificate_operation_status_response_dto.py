

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .certificate_operation_status import CertificateOperationStatus
from .metadata_attribute import MetadataAttribute


class CertificateOperationStatusResponseDto(UniversalBaseModel):
    status: CertificateOperationStatus = pydantic.Field()
    """
    Operation status as known to the Authority Provider
    """

    certificate_data: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="certificateData"),
        pydantic.Field(
            alias="certificateData",
            description="Base64-encoded certificate content. Present when status=COMPLETED for issue/renew. Unused for revoke status responses.",
        ),
    ] = None
    """
    Base64-encoded certificate content. Present when status=COMPLETED for issue/renew. Unused for revoke status responses.
    """

    meta: typing.Optional[typing.List[MetadataAttribute]] = pydantic.Field(default=None)
    """
    Updated technology-specific metadata. The Authority Provider may report a refreshed value on each call.
    """

    reason: typing.Optional[str] = pydantic.Field(default=None)
    """
    Failure detail when `status` is `FAILED`.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(CertificateOperationStatusResponseDto)
