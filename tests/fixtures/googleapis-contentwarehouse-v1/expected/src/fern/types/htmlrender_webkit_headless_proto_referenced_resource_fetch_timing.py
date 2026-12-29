

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class HtmlrenderWebkitHeadlessProtoReferencedResourceFetchTiming(UniversalBaseModel):
    """
    Timing data produced by the fetcher.
    """

    finish_msec: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="finishMsec"), pydantic.Field(alias="finishMsec")
    ] = None
    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    A string identifying the fetcher that added this timing information.
    """

    start_msec: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="startMsec"),
        pydantic.Field(alias="startMsec", description="UNIX epoch timestamps in milliseconds."),
    ] = None
    """
    UNIX epoch timestamps in milliseconds.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
