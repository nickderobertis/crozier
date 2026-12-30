

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class VideoContentSearchDescriptionAnchorFeatures(UniversalBaseModel):
    entity_text_coverage: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="entityTextCoverage"),
        pydantic.Field(
            alias="entityTextCoverage",
            description="When the description anchor text has been recognized as an entity, how much of the description anchor text is covered by the entity mention.",
        ),
    ] = None
    """
    When the description anchor text has been recognized as an entity, how much of the description anchor text is covered by the entity mention.
    """

    in_asr: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="inAsr"),
        pydantic.Field(
            alias="inAsr", description="Whether or not a mention of the description anchor exists in the ASR."
        ),
    ] = None
    """
    Whether or not a mention of the description anchor exists in the ASR.
    """

    is_description_anchor: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isDescriptionAnchor"),
        pydantic.Field(
            alias="isDescriptionAnchor",
            description="Whether or not the anchor was created from the description for use in training data. This will be set to true for positive examples and false for negative examples.",
        ),
    ] = None
    """
    Whether or not the anchor was created from the description for use in training data. This will be set to true for positive examples and false for negative examples.
    """

    span_to_asr_time: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="spanToAsrTime"),
        pydantic.Field(
            alias="spanToAsrTime",
            description="The distance from the ASR sentence to the description anchor time in ms.",
        ),
    ] = None
    """
    The distance from the ASR sentence to the description anchor time in ms.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
