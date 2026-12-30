

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class IndexingConverterShingleFingerprint(UniversalBaseModel):
    """
    Used for storing fingerprints, along with meta-data that expresses how the fingerprint was computed. The metadata can be anything that fits in an uint64.
    """

    metadata: typing.Optional[str] = None
    value: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    Repeated to allow for fingerprints larger than 64-bits.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
