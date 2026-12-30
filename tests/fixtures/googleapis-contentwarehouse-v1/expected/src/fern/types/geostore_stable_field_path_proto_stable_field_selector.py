

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class GeostoreStableFieldPathProtoStableFieldSelector(UniversalBaseModel):
    field_num: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="fieldNum"),
        pydantic.Field(alias="fieldNum", description="Field number to select."),
    ] = None
    """
    Field number to select.
    """

    version_token: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="versionToken"),
        pydantic.Field(
            alias="versionToken",
            description="Select repeated field entry by its version token. If this is used, then the message referenced by field_num must have a token field annotated with the (version_token) field option. Must be omitted for leaf non-repeated fields. If unset for a repeated field, we consider this selector to apply equally to all descendants.",
        ),
    ] = None
    """
    Select repeated field entry by its version token. If this is used, then the message referenced by field_num must have a token field annotated with the (version_token) field option. Must be omitted for leaf non-repeated fields. If unset for a repeated field, we consider this selector to apply equally to all descendants.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
