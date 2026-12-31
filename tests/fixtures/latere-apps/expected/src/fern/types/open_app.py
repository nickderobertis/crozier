

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class OpenApp(UniversalBaseModel):
    """
    An app as a reader without a bearer reads it.
    """

    id: str = pydantic.Field()
    """
    The app's id, which never changes.
    """

    name: str = pydantic.Field()
    """
    The app's display name.
    """

    slug: str = pydantic.Field()
    """
    The app's current slug.
    """

    url: str = pydantic.Field()
    """
    The app's address.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
