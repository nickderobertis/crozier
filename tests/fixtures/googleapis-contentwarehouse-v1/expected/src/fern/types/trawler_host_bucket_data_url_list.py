

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .trawler_host_bucket_data_url_list_request_type import TrawlerHostBucketDataUrlListRequestType


class TrawlerHostBucketDataUrlList(UniversalBaseModel):
    """
    Per each list that wishes to schedule url we return one of these:
    """

    client_can_crawl: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="ClientCanCrawl"),
        pydantic.Field(
            alias="ClientCanCrawl",
            description="Is this client/requestorid allowed to crawl now? (based on resource use)",
        ),
    ] = None
    """
    Is this client/requestorid allowed to crawl now? (based on resource use)
    """

    is_default_node: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="IsDefaultNode"),
        pydantic.Field(alias="IsDefaultNode", description="Is this the 'default' user's list"),
    ] = None
    """
    Is this the 'default' user's list
    """

    is_list_for_url: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="IsListForUrl"),
        pydantic.Field(alias="IsListForUrl", description="Was this the list that a given request landed in?"),
    ] = None
    """
    Was this the list that a given request landed in?
    """

    num_current_fetches: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="NumCurrentFetches"),
        pydantic.Field(alias="NumCurrentFetches", description="# of current active fetches"),
    ] = None
    """
    # of current active fetches
    """

    num_urls: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="NumUrls"),
        pydantic.Field(alias="NumUrls", description="# of urls currently in the queue"),
    ] = None
    """
    # of urls currently in the queue
    """

    partner_total_capacity_qps: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="PartnerTotalCapacityQps"),
        pydantic.Field(
            alias="PartnerTotalCapacityQps",
            description="Total qps for this partner dedicated hostload, for non partner it will be -1.0.",
        ),
    ] = None
    """
    Total qps for this partner dedicated hostload, for non partner it will be -1.0.
    """

    partner_total_used_qps: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="PartnerTotalUsedQps"),
        pydantic.Field(
            alias="PartnerTotalUsedQps",
            description="Currently used qps for this partner dedicated hostlaod, for non partner it will be -1.0.",
        ),
    ] = None
    """
    Currently used qps for this partner dedicated hostlaod, for non partner it will be -1.0.
    """

    request_type: typing_extensions.Annotated[
        typing.Optional[TrawlerHostBucketDataUrlListRequestType],
        FieldMetadata(alias="RequestType"),
        pydantic.Field(alias="RequestType", description="The type of the request (low latency vs. high throughput)"),
    ] = None
    """
    The type of the request (low latency vs. high throughput)
    """

    requestor_fp: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="RequestorFp"),
        pydantic.Field(alias="RequestorFp", description="The fp64 of the requestor string"),
    ] = None
    """
    The fp64 of the requestor string
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
