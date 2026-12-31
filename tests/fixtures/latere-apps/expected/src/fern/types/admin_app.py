

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class AdminApp(UniversalBaseModel):
    id: str
    name: str
    paused_by: str = pydantic.Field()
    """
    `platform` while the platform paused the app, empty otherwise.
    """

    picture: typing.Optional[typing.Dict[str, typing.Any]] = None
    slug: str
    state: str
    url: str
    visibility: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
