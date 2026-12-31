

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .compose_app import ComposeApp
from .compose_app_store_info import ComposeAppStoreInfo


class ComposeAppWithStoreInfo(UniversalBaseModel):
    """
    Schema for `ComposeAppOK` response.

    > Do not mistake it as `ComposeAppStoreInfo` which is just store information of a compose app.
    """

    store_info: typing.Optional[ComposeAppStoreInfo] = None
    compose: typing.Optional[ComposeApp] = None
    status: typing.Optional[str] = None
    update_available: typing.Optional[bool] = None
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
