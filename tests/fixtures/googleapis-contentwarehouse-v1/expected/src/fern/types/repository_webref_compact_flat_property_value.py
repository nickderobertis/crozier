

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata


class RepositoryWebrefCompactFlatPropertyValue(UniversalBaseModel):
    """
    Flattened version of possibly nested compound values. This means that the `value` in here is *never* a `compound_value` and all predicate MIDs on the nested path are collapsed into the repeated `predicate_encoded_mid` field. When `predicate_encoded_mid` contains only one predicate, this is equivalent to a CompactKgPropertyValue.
    """

    predicate_encoded_mid: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="predicateEncodedMid"),
        pydantic.Field(alias="predicateEncodedMid"),
    ] = None
    property_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="propertyName"),
        pydantic.Field(
            alias="propertyName",
            description="The property corresponding to predicte_encoded_mid above. This is populated in some non-serving tables.",
        ),
    ] = None
    """
    The property corresponding to predicte_encoded_mid above. This is populated in some non-serving tables.
    """

    value: typing.Optional[typing.List["RepositoryWebrefCompactKgValue"]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .repository_webref_compact_kg_property_value import RepositoryWebrefCompactKgPropertyValue
from .repository_webref_compact_kg_topic import RepositoryWebrefCompactKgTopic
from .repository_webref_compact_kg_value import RepositoryWebrefCompactKgValue

update_forward_refs(
    RepositoryWebrefCompactFlatPropertyValue,
    RepositoryWebrefCompactKgPropertyValue=RepositoryWebrefCompactKgPropertyValue,
    RepositoryWebrefCompactKgTopic=RepositoryWebrefCompactKgTopic,
    RepositoryWebrefCompactKgValue=RepositoryWebrefCompactKgValue,
)
