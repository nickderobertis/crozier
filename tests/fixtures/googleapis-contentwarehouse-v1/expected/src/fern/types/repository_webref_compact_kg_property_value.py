

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .repository_webref_compact_kg_property_value_value_status import RepositoryWebrefCompactKgPropertyValueValueStatus


class RepositoryWebrefCompactKgPropertyValue(UniversalBaseModel):
    """
    Analog to freebase::PropertyValue
    """

    encoded_mid: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="encodedMid"), pydantic.Field(alias="encodedMid")
    ] = None
    hrid: typing.Optional[str] = None
    value: typing.Optional[typing.List["RepositoryWebrefCompactKgValue"]] = None
    value_status: typing_extensions.Annotated[
        typing.Optional[RepositoryWebrefCompactKgPropertyValueValueStatus],
        FieldMetadata(alias="valueStatus"),
        pydantic.Field(alias="valueStatus"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .repository_webref_compact_kg_topic import RepositoryWebrefCompactKgTopic
from .repository_webref_compact_kg_value import RepositoryWebrefCompactKgValue

update_forward_refs(
    RepositoryWebrefCompactKgPropertyValue,
    RepositoryWebrefCompactKgTopic=RepositoryWebrefCompactKgTopic,
    RepositoryWebrefCompactKgValue=RepositoryWebrefCompactKgValue,
)
