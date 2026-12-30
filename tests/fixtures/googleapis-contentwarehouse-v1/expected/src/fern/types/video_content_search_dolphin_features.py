

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class VideoContentSearchDolphinFeatures(UniversalBaseModel):
    alt_query: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="altQuery"),
        pydantic.Field(alias="altQuery", description="The alt query used for building the Dolphin example."),
    ] = None
    """
    The alt query used for building the Dolphin example.
    """

    answer: typing.Optional[str] = pydantic.Field(default=None)
    """
    The answer used for building the Dolphin example.
    """

    query: typing.Optional[str] = pydantic.Field(default=None)
    """
    The query used for building the Dolphin example.
    """

    time_ms: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="timeMs"),
        pydantic.Field(alias="timeMs", description="The time stamp of the video anchor in milliseconds."),
    ] = None
    """
    The time stamp of the video anchor in milliseconds.
    """

    title: typing.Optional[str] = pydantic.Field(default=None)
    """
    The title used for building the Dolphin example.
    """

    url: typing.Optional[str] = pydantic.Field(default=None)
    """
    The url of the video.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
