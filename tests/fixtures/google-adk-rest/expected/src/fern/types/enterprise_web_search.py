

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .phish_block_threshold import PhishBlockThreshold


class EnterpriseWebSearch(UniversalBaseModel):
    """
    Tool to search public web data, powered by Vertex AI Search and Sec4 compliance.

    This data type is not supported in Gemini API.
    """

    blocking_confidence: typing_extensions.Annotated[
        typing.Optional[PhishBlockThreshold],
        FieldMetadata(alias="blockingConfidence"),
        pydantic.Field(
            alias="blockingConfidence",
            description="Optional. Sites with confidence level chosen & above this value will be blocked from the search results.",
        ),
    ] = None
    """
    Optional. Sites with confidence level chosen & above this value will be blocked from the search results.
    """

    exclude_domains: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="excludeDomains"),
        pydantic.Field(
            alias="excludeDomains",
            description="Optional. List of domains to be excluded from the search results. The default limit is 2000 domains.",
        ),
    ] = None
    """
    Optional. List of domains to be excluded from the search results. The default limit is 2000 domains.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
