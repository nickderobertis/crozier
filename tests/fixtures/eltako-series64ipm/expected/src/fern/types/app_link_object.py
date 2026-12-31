

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class AppLinkObject(UniversalBaseModel):
    """
    Download links for different platforms (optional)
    """

    android: typing.Optional[str] = pydantic.Field(default=None)
    """
    Android play store link (optional)
    """

    ios: typing.Optional[str] = pydantic.Field(default=None)
    """
    iOS app store link (optional)
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
