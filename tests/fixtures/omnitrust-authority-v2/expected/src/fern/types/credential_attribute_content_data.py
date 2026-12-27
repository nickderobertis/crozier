

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata


class CredentialAttributeContentData(UniversalBaseModel):
    uuid_: typing_extensions.Annotated[
        str, FieldMetadata(alias="uuid"), pydantic.Field(alias="uuid", description="Object identifier")
    ]
    """
    Object identifier
    """

    name: str = pydantic.Field()
    """
    Object Name
    """

    kind: str = pydantic.Field()
    """
    Credential Kind
    """

    attributes: typing.List["DataAttributeV2"] = pydantic.Field()
    """
    List of Credential Attributes
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .base_attribute_content_dto_v2 import BaseAttributeContentDtoV2
from .credential_attribute_content_v2 import CredentialAttributeContentV2
from .data_attribute_v2 import DataAttributeV2

update_forward_refs(
    CredentialAttributeContentData,
    BaseAttributeContentDtoV2=BaseAttributeContentDtoV2,
    CredentialAttributeContentV2=CredentialAttributeContentV2,
    DataAttributeV2=DataAttributeV2,
)
