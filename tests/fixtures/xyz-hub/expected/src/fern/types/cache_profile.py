

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class CacheProfile(UniversalBaseModel):
    """
    Provides cache information used to determine where and for how long the content should be held. Each of the properties of this object represents a component and its TTL (time-to-live) in seconds, where zero value means the content should not be cached.
    """

    browser_ttl: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="browserTTL"),
        pydantic.Field(
            alias="browserTTL", description="For how long, in seconds, the client should hold the content cached."
        ),
    ] = None
    """
    For how long, in seconds, the client should hold the content cached.
    """

    cdn_ttl: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="cdnTTL"),
        pydantic.Field(alias="cdnTTL", description="For how long, in seconds, the CDN should hold the content cached."),
    ] = None
    """
    For how long, in seconds, the CDN should hold the content cached.
    """

    service_ttl: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="serviceTTL"),
        pydantic.Field(
            alias="serviceTTL", description="For how long, in seconds, Data Hub should hold the content cached."
        ),
    ] = None
    """
    For how long, in seconds, Data Hub should hold the content cached.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
