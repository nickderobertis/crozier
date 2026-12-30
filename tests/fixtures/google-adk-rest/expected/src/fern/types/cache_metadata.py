

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class CacheMetadata(UniversalBaseModel):
    """
    Metadata for context cache associated with LLM responses.

    This class stores cache identification, usage tracking, and lifecycle
    information for a particular cache instance. It can be in two states:

    1. Active cache state: cache_name is set, all fields populated
    2. Fingerprint-only state: cache_name is None, only fingerprint and
       contents_count are set for prefix matching

    Token counts (cached and total) are available in the LlmResponse.usage_metadata
    and should be accessed from there to avoid duplication.

    Attributes:
        cache_name: The full resource name of the cached content (e.g.,
            'projects/123/locations/us-central1/cachedContents/456').
            None when no active cache exists (fingerprint-only state).
        expire_time: Unix timestamp when the cache expires. None when no
            active cache exists.
        fingerprint: Hash of cacheable contents (instruction + tools + contents).
            Always present for prefix matching.
        invocations_used: Number of invocations this cache has been used for.
            None when no active cache exists.
        contents_count: Number of contents. When active cache exists, this is
            the count of cached contents. When no active cache exists, this is
            the count of the cacheable content prefix used for fingerprinting.
        created_at: Unix timestamp when the cache was created. None when
            no active cache exists.
    """

    cache_name: typing.Optional[str] = pydantic.Field(default=None)
    """
    Full resource name of the cached content (None if no active cache)
    """

    expire_time: typing.Optional[float] = pydantic.Field(default=None)
    """
    Unix timestamp when cache expires (None if no active cache)
    """

    fingerprint: str = pydantic.Field()
    """
    Hash of cacheable contents used to detect changes
    """

    invocations_used: typing.Optional[int] = pydantic.Field(default=None)
    """
    Number of invocations this cache has been used for (None if no active cache)
    """

    contents_count: int = pydantic.Field()
    """
    Number of contents (cached contents when active cache exists, cacheable content prefix when no active cache)
    """

    created_at: typing.Optional[float] = pydantic.Field(default=None)
    """
    Unix timestamp when cache was created (None if no active cache)
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
