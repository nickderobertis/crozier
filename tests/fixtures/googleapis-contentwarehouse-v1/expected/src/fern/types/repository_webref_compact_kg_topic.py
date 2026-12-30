

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata


class RepositoryWebrefCompactKgTopic(UniversalBaseModel):
    """
    Analog to freebase::Topic
    """

    mid: typing.Optional[str] = pydantic.Field(default=None)
    """
    Mid of the topic; only filled in if no values.
    """

    property_value: typing_extensions.Annotated[
        typing.Optional[typing.List["RepositoryWebrefCompactKgPropertyValue"]],
        FieldMetadata(alias="propertyValue"),
        pydantic.Field(alias="propertyValue"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .repository_webref_compact_kg_property_value import RepositoryWebrefCompactKgPropertyValue
from .repository_webref_compact_kg_value import RepositoryWebrefCompactKgValue

update_forward_refs(
    RepositoryWebrefCompactKgTopic,
    RepositoryWebrefCompactKgPropertyValue=RepositoryWebrefCompactKgPropertyValue,
    RepositoryWebrefCompactKgValue=RepositoryWebrefCompactKgValue,
)
