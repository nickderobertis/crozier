

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .redirect_url_object import RedirectUrlObject


class RedirectUrl(UniversalBaseModel):
    object: RedirectUrlObject
    id: str
    url: str
    created_at: int = pydantic.Field()
    """
    Unix timestamp of creation.
    """

    updated_at: int = pydantic.Field()
    """
    Unix timestamp of last update.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
