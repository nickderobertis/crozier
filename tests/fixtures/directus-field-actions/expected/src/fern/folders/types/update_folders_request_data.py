

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class UpdateFoldersRequestData(UniversalBaseModel):
    name: str = pydantic.Field()
    """
    Name of the folder.
    """

    parent: typing.Optional[int] = pydantic.Field(default=None)
    """
    Unique identifier of the parent folder. This allows for nested folders.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
