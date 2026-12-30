

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ProjectPage(UniversalBaseModel):
    pagename: str
    image_url: typing.Optional[str] = None
    text: typing.Optional[str] = None
    state: typing.Optional[str] = None
    username: typing.Optional[str] = pydantic.Field(default=None)
    """
    This field will not be included if the requestor is not authorized to see it
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
