

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .app_store_info import AppStoreInfo
from .scheme import Scheme
from .store_app_id import StoreAppId
from .tips_store_info import TipsStoreInfo


class ComposeAppStoreInfo(UniversalBaseModel):
    store_app_id: typing.Optional[StoreAppId] = None
    title: typing.Dict[str, str]
    image: typing.Optional[typing.Dict[str, str]] = None
    description: typing.Dict[str, str]
    tagline: typing.Dict[str, str]
    icon: str
    screenshot_link: typing.List[str]
    thumbnail: str
    author: str
    developer: str
    category: str
    tips: TipsStoreInfo
    scheme: typing.Optional[Scheme] = None
    hostname: typing.Optional[str] = None
    port_map: str
    index: str
    apps: typing.Optional[typing.Dict[str, AppStoreInfo]] = pydantic.Field(default=None)
    """
    The key is the name of a container app, and the value is the StoreInfo of this container app.
    """

    main: typing.Optional[str] = pydantic.Field(default=None)
    """
    The main service is one of the services that the user will interact with.
    """

    architectures: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    The architectures supported by the compose app. If the architecture of the host is not in this list, the compose app will not be installed.
    """

    is_uncontrolled: typing.Optional[bool] = pydantic.Field(default=None)
    """
    the mean the image tag is custom. not stable or latest
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
