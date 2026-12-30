

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .freshness_options import FreshnessOptions
from .object_display_options import ObjectDisplayOptions


class ObjectOptions(UniversalBaseModel):
    """
    The options for an object.
    """

    display_options: typing_extensions.Annotated[
        typing.Optional[ObjectDisplayOptions],
        FieldMetadata(alias="displayOptions"),
        pydantic.Field(
            alias="displayOptions",
            description="The options that determine how the object is displayed in the Cloud Search results page.",
        ),
    ] = None
    """
    The options that determine how the object is displayed in the Cloud Search results page.
    """

    freshness_options: typing_extensions.Annotated[
        typing.Optional[FreshnessOptions],
        FieldMetadata(alias="freshnessOptions"),
        pydantic.Field(alias="freshnessOptions", description="The freshness options for an object."),
    ] = None
    """
    The freshness options for an object.
    """

    suggestion_filtering_operators: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="suggestionFilteringOperators"),
        pydantic.Field(
            alias="suggestionFilteringOperators",
            description='Operators that can be used to filter suggestions. For Suggest API, only operators mentioned here will be honored in the FilterOptions. Only TEXT and ENUM operators are supported. NOTE: "objecttype", "type" and "mimetype" are already supported. This property is to configure schema specific operators. Even though this is an array, only one operator can be specified. This is an array for future extensibility. Operators mapping to multiple properties within the same object are not supported. If the operator spans across different object types, this option has to be set once for each object definition.',
        ),
    ] = None
    """
    Operators that can be used to filter suggestions. For Suggest API, only operators mentioned here will be honored in the FilterOptions. Only TEXT and ENUM operators are supported. NOTE: "objecttype", "type" and "mimetype" are already supported. This property is to configure schema specific operators. Even though this is an array, only one operator can be specified. This is an array for future extensibility. Operators mapping to multiple properties within the same object are not supported. If the operator spans across different object types, this option has to be set once for each object definition.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
