

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class NlpSemanticParsingLocalStarRatings(UniversalBaseModel):
    """
    Star ratings constraints, mostly relevant for hotels. There is an implicit OR relation between these. E.g., for "three star or four star hotel" both three and four would be set to true. Next Available ID: 13.
    """

    five: typing.Optional[bool] = None
    four: typing.Optional[bool] = None
    four_and_a_half: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="fourAndAHalf"), pydantic.Field(alias="fourAndAHalf")
    ] = None
    one: typing.Optional[bool] = None
    one_and_a_half: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="oneAndAHalf"), pydantic.Field(alias="oneAndAHalf")
    ] = None
    or_fewer: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="orFewer"), pydantic.Field(alias="orFewer")
    ] = None
    or_more: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="orMore"),
        pydantic.Field(
            alias="orMore",
            description="If this field is set, exactly one of the star classes above should be set, and the interpretation should be that at least that many stars should be present.",
        ),
    ] = None
    """
    If this field is set, exactly one of the star classes above should be set, and the interpretation should be that at least that many stars should be present.
    """

    three: typing.Optional[bool] = None
    three_and_a_half: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="threeAndAHalf"), pydantic.Field(alias="threeAndAHalf")
    ] = None
    two: typing.Optional[bool] = None
    two_and_a_half: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="twoAndAHalf"), pydantic.Field(alias="twoAndAHalf")
    ] = None
    unspecified: typing.Optional[bool] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
