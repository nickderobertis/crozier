

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .image_moosedog_crawl_state_code import ImageMoosedogCrawlStateCode
from .image_moosedog_crawl_state_not_crawled_reason import ImageMoosedogCrawlStateNotCrawledReason
from .util_status_proto import UtilStatusProto


class ImageMoosedogCrawlState(UniversalBaseModel):
    code: typing.Optional[ImageMoosedogCrawlStateCode] = None
    detailed_reason: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="detailedReason"),
        pydantic.Field(
            alias="detailedReason",
            description="Each of the above not_crawled_reason will have a set of detailed reason defined in crawler/trawler/trawler_enums.proto.",
        ),
    ] = None
    """
    Each of the above not_crawled_reason will have a set of detailed reason defined in crawler/trawler/trawler_enums.proto.
    """

    internal_status: typing_extensions.Annotated[
        typing.Optional[UtilStatusProto],
        FieldMetadata(alias="internalStatus"),
        pydantic.Field(
            alias="internalStatus",
            description="The status returned when RPCs are used to internally fetch the image (eg. from FIFE).",
        ),
    ] = None
    """
    The status returned when RPCs are used to internally fetch the image (eg. from FIFE).
    """

    is_terminal: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isTerminal"),
        pydantic.Field(alias="isTerminal", description="Specifies if the current crawl state is terminal."),
    ] = None
    """
    Specifies if the current crawl state is terminal.
    """

    no_index_after_timestamp: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="noIndexAfterTimestamp"),
        pydantic.Field(
            alias="noIndexAfterTimestamp",
            description="Time in seconds since epoch after which this image should be considered unavailable.",
        ),
    ] = None
    """
    Time in seconds since epoch after which this image should be considered unavailable.
    """

    not_crawled_reason: typing_extensions.Annotated[
        typing.Optional[ImageMoosedogCrawlStateNotCrawledReason],
        FieldMetadata(alias="notCrawledReason"),
        pydantic.Field(alias="notCrawledReason"),
    ] = None
    overrode_terminal_state: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="overrodeTerminalState"),
        pydantic.Field(
            alias="overrodeTerminalState",
            description="When true, it means that a non-terminal state has overwrote a terminal one.",
        ),
    ] = None
    """
    When true, it means that a non-terminal state has overwrote a terminal one.
    """

    repid: typing.Optional[str] = pydantic.Field(default=None)
    """
    The repid for the urls. This repid is the id given to the dupe cluster this url belongs to.
    """

    roboted_agents: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="robotedAgents"),
        pydantic.Field(
            alias="robotedAgents",
            description="A comma separated list of user agents for which this image should be considered roboted. All images are crawled using googlebot-images and this exists here purely for informative reasons.",
        ),
    ] = None
    """
    A comma separated list of user agents for which this image should be considered roboted. All images are crawled using googlebot-images and this exists here purely for informative reasons.
    """

    url: typing.Optional[str] = pydantic.Field(default=None)
    """
    The url at which we crawled this content. With us starting to use repids the crawl table key no longer is suggestive of the url. In addition this is used in Amarna to detect race conditions between a reference changing its crawl directive and the original crawl job finishing.
    """

    url_deleted: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="urlDeleted"),
        pydantic.Field(
            alias="urlDeleted",
            description="Set to true if the url is taken down by clients. This indicates that this crawl state is used to fast remove the crawl result of the url instead of waiting for Multiverse crawl results. For more information, please refer to go/amarna-url-deletion.",
        ),
    ] = None
    """
    Set to true if the url is taken down by clients. This indicates that this crawl state is used to fast remove the crawl result of the url instead of waiting for Multiverse crawl results. For more information, please refer to go/amarna-url-deletion.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
