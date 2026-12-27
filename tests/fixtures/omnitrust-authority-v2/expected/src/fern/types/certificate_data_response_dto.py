

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .certificate_type import CertificateType
from .metadata_attribute import MetadataAttribute


class CertificateDataResponseDto(UniversalBaseModel):
    certificate_data: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="certificateData"),
        pydantic.Field(
            alias="certificateData",
            description="Base64 encoded Certificate content. Required for synchronous (HTTP 200) responses; absent for asynchronous (HTTP 202) responses, where the operation is still in flight and only optional metadata may be carried in the body.",
        ),
    ] = None
    """
    Base64 encoded Certificate content. Required for synchronous (HTTP 200) responses; absent for asynchronous (HTTP 202) responses, where the operation is still in flight and only optional metadata may be carried in the body.
    """

    uuid_: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="uuid"),
        pydantic.Field(alias="uuid", description="UUID of Certificate"),
    ] = None
    """
    UUID of Certificate
    """

    meta: typing.Optional[typing.List[MetadataAttribute]] = pydantic.Field(default=None)
    """
    Metadata for the Certificate
    """

    certificate_type: typing_extensions.Annotated[
        typing.Optional[CertificateType],
        FieldMetadata(alias="certificateType"),
        pydantic.Field(alias="certificateType", description="Type of the Certificate"),
    ] = None
    """
    Type of the Certificate
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(CertificateDataResponseDto)
