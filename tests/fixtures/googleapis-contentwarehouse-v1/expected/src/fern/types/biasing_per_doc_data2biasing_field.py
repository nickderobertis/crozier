

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class BiasingPerDocData2BiasingField(UniversalBaseModel):
    compressed_name: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="compressedName"),
        pydantic.Field(alias="compressedName", description="A fingerprint of the actual name of the field."),
    ] = None
    """
    A fingerprint of the actual name of the field.
    """

    value: typing.Optional[float] = pydantic.Field(default=None)
    """
    The value, under various representations to get maximum compression. Exactly one of them is guaranteed to be filled. value as a double.
    """

    value_float: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="valueFloat"),
        pydantic.Field(
            alias="valueFloat",
            description="a floating value, represented as an integer by converting using floating_value * 1000. Useable for all floating values that need 3 digits of precision, and are small enough.",
        ),
    ] = None
    """
    a floating value, represented as an integer by converting using floating_value * 1000. Useable for all floating values that need 3 digits of precision, and are small enough.
    """

    value_int: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="valueInt"),
        pydantic.Field(alias="valueInt", description="value as an int32. When the value is encode-able as an integer."),
    ] = None
    """
    value as an int32. When the value is encode-able as an integer.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
