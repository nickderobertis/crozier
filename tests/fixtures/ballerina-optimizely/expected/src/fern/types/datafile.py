

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class Datafile(UniversalBaseModel):
    id: typing.Optional[int] = pydantic.Field(default=None)
    """
    ID of Datafile.
    """

    latest_file_size: typing.Optional[int] = pydantic.Field(default=None)
    """
    The current size in bytes of the Datafile.
    """

    other_urls: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    List of other URLs where this Datafile is also available.
    """

    revision: typing.Optional[int] = pydantic.Field(default=None)
    """
    Current revision number.
    """

    sdk_key: typing.Optional[str] = pydantic.Field(default=None)
    """
    Unique key to identify this specific Environment and Datafile programmatically in our SDKs.
    """

    url: typing.Optional[str] = pydantic.Field(default=None)
    """
    URL where this Datafile is available.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
