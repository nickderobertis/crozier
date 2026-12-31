

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .enum_object import EnumObject


class CharacteristicObject(UniversalBaseModel):
    """
    Meta-data for individual characteristics a certain feature is composed of.
    """

    category: typing.Optional[str] = pydantic.Field(default=None)
    """
    Holds information whether the characteristic can be categorized as an info, setting or function characteristic.
    """

    default_value: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="defaultValue"),
        pydantic.Field(
            alias="defaultValue",
            description="Denotes the default value of a characteristic in conjunction with its product.",
        ),
    ] = None
    """
    Denotes the default value of a characteristic in conjunction with its product.
    """

    enums: typing.Optional[EnumObject] = None
    identifier: typing.Optional[str] = pydantic.Field(default=None)
    """
    Descriptive name that uniquely identifies a characteristic within the scope of an individual product.
    """

    maximum: typing.Optional[float] = pydantic.Field(default=None)
    """
    Maximum valid numeric value the characteristic can be assigned to.
    """

    minimum: typing.Optional[float] = pydantic.Field(default=None)
    """
    Minimum valid numeric value the characteristic can be assigned to.
    """

    read_only: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="readOnly"),
        pydantic.Field(
            alias="readOnly", description="Denotes whether the characteristic is editable via REST API or not."
        ),
    ] = None
    """
    Denotes whether the characteristic is editable via REST API or not.
    """

    step: typing.Optional[float] = pydantic.Field(default=None)
    """
    Specifies the increments at which the characteristic can assume values.
    """

    storage_frequency: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="storageFrequency"),
        pydantic.Field(
            alias="storageFrequency",
            description="Denotes the frequency with which the characteristics value is stored under the filesystem of the product.",
        ),
    ] = None
    """
    Denotes the frequency with which the characteristics value is stored under the filesystem of the product.
    """

    type: typing.Optional[str] = pydantic.Field(default=None)
    """
    Distinctive field that specifies what type of metadata the particular characteristic consists of.
    """

    underlying_data_type: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="underlyingDataType"),
        pydantic.Field(
            alias="underlyingDataType", description="Describes the underlying data type of a characteristic."
        ),
    ] = None
    """
    Describes the underlying data type of a characteristic.
    """

    unit: typing.Optional[str] = pydantic.Field(default=None)
    """
    Descriptive, human-readable abbreviation for the unit that the number characteristic assumes.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
