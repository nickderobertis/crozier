

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .personalization_maps_alias_alias_id_type import PersonalizationMapsAliasAliasIdType


class PersonalizationMapsAliasAliasId(UniversalBaseModel):
    """
    A unique association of an AliasType and a number to identify this alias.
    """

    sub_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="subId"),
        pydantic.Field(
            alias="subId",
            description="A unique identifier for this alias, this identifier is unique to the type of this Alias. This means that aliases of different types can have the same sub_id, hence always use the full AliasId message to refer to an alias, not this field only. Because HOME and WORK aliases are unique, aliases of type HOME or WORK always have sub_id 0.",
        ),
    ] = None
    """
    A unique identifier for this alias, this identifier is unique to the type of this Alias. This means that aliases of different types can have the same sub_id, hence always use the full AliasId message to refer to an alias, not this field only. Because HOME and WORK aliases are unique, aliases of type HOME or WORK always have sub_id 0.
    """

    type: typing.Optional[PersonalizationMapsAliasAliasIdType] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
