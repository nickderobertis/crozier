

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .logs_proto_indexing_crawler_id_crawler_id_proto_country import LogsProtoIndexingCrawlerIdCrawlerIdProtoCountry
from .logs_proto_indexing_crawler_id_crawler_id_proto_device_type import (
    LogsProtoIndexingCrawlerIdCrawlerIdProtoDeviceType,
)
from .logs_proto_indexing_crawler_id_crawler_id_proto_index_growth_expt_type import (
    LogsProtoIndexingCrawlerIdCrawlerIdProtoIndexGrowthExptType,
)
from .logs_proto_indexing_crawler_id_crawler_id_proto_language import LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage
from .logs_proto_indexing_crawler_id_crawler_id_proto_language_code import (
    LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguageCode,
)


class LogsProtoIndexingCrawlerIdCrawlerIdProto(UniversalBaseModel):
    """
    Proto-representation of the Crawler-ID in Web-Search (Alexandria-Scope). The string-representation (covered in //indexing/crawler_id/scope/alexandria/crawler_id.h) and the proto-representation are identical in meaning. For more information in regard to the crawler_id, please look at //depot/google3/indexing/crawler_id Used within the following components: - WebMirror: To understand the parsed crawler-ID and apply attributes within their own tables. - Serving : to identify the crawler-ID within the GenericSearchResponse, which implies being stored in the MDU and returned by ascorer to Superroot. - QSessions: To store the crawler-ID in all logged events for analysis. The default values represent the 'empty string' crawler-ID for the Alexandria-scope.
    """

    country: typing.Optional[LogsProtoIndexingCrawlerIdCrawlerIdProtoCountry] = pydantic.Field(default=None)
    """
    The country to crawl the country from, defaults to the default non-specified crawling node (which is interpreted by most web-servers as USA). When specified, the crawling will fetch the document from a node in that country instead.
    """

    device_type: typing_extensions.Annotated[
        typing.Optional[LogsProtoIndexingCrawlerIdCrawlerIdProtoDeviceType],
        FieldMetadata(alias="deviceType"),
        pydantic.Field(
            alias="deviceType",
            description="The device type, which maps into the useragent to be set when initiating the fetch-request, e.g. desktop-googlebot vs. smartphone-googlebot.",
        ),
    ] = None
    """
    The device type, which maps into the useragent to be set when initiating the fetch-request, e.g. desktop-googlebot vs. smartphone-googlebot.
    """

    index_growth_expt_type: typing_extensions.Annotated[
        typing.Optional[LogsProtoIndexingCrawlerIdCrawlerIdProtoIndexGrowthExptType],
        FieldMetadata(alias="indexGrowthExptType"),
        pydantic.Field(
            alias="indexGrowthExptType",
            description="Specifies whether the document is a duplicated document from the index growth experiment, detailed at go/indexsize_exp, defaults to not in any experiment.",
        ),
    ] = None
    """
    Specifies whether the document is a duplicated document from the index growth experiment, detailed at go/indexsize_exp, defaults to not in any experiment.
    """

    language: typing.Optional[LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguage] = pydantic.Field(default=None)
    """
    The language being set by the crawler. Defaults to UNKNOWN_LANGUAGE which indicates to not apply an accept-language header on the FetchRequest. When a language is specified, on crawling this language is converted into an accept-language header (e.g. GERMAN -> "Accept-language: de"). Script variations, e.g. ZH-HANS vs. ZH-HANT, are handled as different enum values (e.g. CHINESE vs. CHINESE_T).
    """

    language_code: typing_extensions.Annotated[
        typing.Optional[LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguageCode],
        FieldMetadata(alias="languageCode"),
        pydantic.Field(
            alias="languageCode",
            description="Language-code used for identifying the locale of the document. 'language' and 'country' above are used for web-based documents, representing the detected language of the document and the country it was crawled from. The language code here, however, rather represents an artifical language_code applied to manually translated webpages (e.g. feeds), for instance for the pidgin-usecase. They are limited to the set of III-codes being supported by the client, yet are beyond the enum in 'language', e.g. to support variants of English across different countries.",
        ),
    ] = None
    """
    Language-code used for identifying the locale of the document. 'language' and 'country' above are used for web-based documents, representing the detected language of the document and the country it was crawled from. The language code here, however, rather represents an artifical language_code applied to manually translated webpages (e.g. feeds), for instance for the pidgin-usecase. They are limited to the set of III-codes being supported by the client, yet are beyond the enum in 'language', e.g. to support variants of English across different countries.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
