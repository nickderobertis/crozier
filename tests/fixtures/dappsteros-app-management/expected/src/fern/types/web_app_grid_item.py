

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .scheme import Scheme
from .store_app_author_type import StoreAppAuthorType
from .store_app_id import StoreAppId
from .web_app_grid_item_app_type import WebAppGridItemAppType


class WebAppGridItem(UniversalBaseModel):
    """
    (internal use ONLY)
    """

    store_app_id: typing.Optional[StoreAppId] = None
    scheme: typing.Optional[Scheme] = None
    status: typing.Optional[str] = None
    name: typing.Optional[str] = None
    title: typing.Optional[typing.Dict[str, str]] = None
    icon: typing.Optional[str] = None
    author_type: typing.Optional[StoreAppAuthorType] = None
    app_type: WebAppGridItemAppType
    hostname: typing.Optional[str] = None
    port: typing.Optional[str] = None
    index: typing.Optional[str] = None
    image: typing.Optional[str] = None
    is_uncontrolled: typing.Optional[bool] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
