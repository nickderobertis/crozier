

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .metadata_attribute import MetadataAttribute
from .request_attribute import RequestAttribute


class CertificateOperationStatusRequestDto(UniversalBaseModel):
    ra_profile_attributes: typing_extensions.Annotated[
        typing.List[RequestAttribute],
        FieldMetadata(alias="raProfileAttributes"),
        pydantic.Field(alias="raProfileAttributes", description="List of RA Profile attributes"),
    ]
    """
    List of RA Profile attributes
    """

    meta: typing.Optional[typing.List[MetadataAttribute]] = pydantic.Field(default=None)
    """
    Technology-specific metadata that was returned by the Authority Provider in the original `202 Accepted` response, sent back here so the Authority Provider can resolve the in-flight operation and report its status.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(CertificateOperationStatusRequestDto)
