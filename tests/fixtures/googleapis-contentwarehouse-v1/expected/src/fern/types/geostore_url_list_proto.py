

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .geostore_url_proto import GeostoreUrlProto


class GeostoreUrlListProto(UniversalBaseModel):
    """
    Hold a list of URLs, usually to contain translations of a single URL.
    """

    url: typing.Optional[typing.List[GeostoreUrlProto]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
