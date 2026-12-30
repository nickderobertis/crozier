

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .trawler_fetch_reply_data_web_io_info_webio_percentage_tier import (
    TrawlerFetchReplyDataWebIoInfoWebioPercentageTier,
)


class TrawlerFetchReplyDataWebIoInfo(UniversalBaseModel):
    """
    WebIO is the new hostload model introduced in 2023. It measures the occupancy of 1 outgoing fetch connection for 1 minute.
    """

    webio: typing.Optional[float] = None
    webio_percentage_tier: typing_extensions.Annotated[
        typing.Optional[TrawlerFetchReplyDataWebIoInfoWebioPercentageTier],
        FieldMetadata(alias="webioPercentageTier"),
        pydantic.Field(alias="webioPercentageTier"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
