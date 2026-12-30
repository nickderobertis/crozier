

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class HtmlrenderWebkitHeadlessProtoChromiumTrace(UniversalBaseModel):
    """
    A message to describe the trace events returned by Chromium.
    """

    chromium_trace: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="chromiumTrace"), pydantic.Field(alias="chromiumTrace")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
