

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class FolderRead(UniversalBaseModel):
    name: str
    description: typing.Optional[str] = None
    auth_settings: typing.Optional[typing.Dict[str, typing.Any]] = pydantic.Field(default=None)
    """
    Authentication settings for the folder/project
    """

    id: str
    parent_id: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
