

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .launch_data_android import LaunchDataAndroid
from .launch_data_tizen import LaunchDataTizen


class LaunchData(UniversalBaseModel):
    """
    How to open a title on a provider — exact deep link when known, otherwise the provider's search page; native intents for TVs.
    """

    web: str
    search: str
    android: typing.Optional[LaunchDataAndroid] = None
    tizen: typing.Optional[LaunchDataTizen] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
