

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class TrawlerThrottleClientData(UniversalBaseModel):
    is_bandwidth_throttle: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="IsBandwidthThrottle"), pydantic.Field(alias="IsBandwidthThrottle")
    ] = None
    max_allowed_rate: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="MaxAllowedRate"),
        pydantic.Field(
            alias="MaxAllowedRate",
            description="Max doc_requestor urls/second allowed from this client to this fetcher.",
        ),
    ] = None
    """
    Max doc_requestor urls/second allowed from this client to this fetcher.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
