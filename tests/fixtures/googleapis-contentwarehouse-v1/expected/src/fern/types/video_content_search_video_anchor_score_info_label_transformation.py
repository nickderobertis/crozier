

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class VideoContentSearchVideoAnchorScoreInfoLabelTransformation(UniversalBaseModel):
    """
    Used to store the label before label cleaning or other transformations. If the label goes through multiple transformations, the original_label vector will include the transformations in chronological order.
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    A label for the transformation.
    """

    source_label: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="sourceLabel"),
        pydantic.Field(alias="sourceLabel", description="The label that was transformated from."),
    ] = None
    """
    The label that was transformated from.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
