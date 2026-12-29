

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from .change_model import ChangeModel
from .resource_tag_change_model_tag_action import ResourceTagChangeModelTagAction


class ResourceTagChangeModel(ChangeModel):
    original_key: typing.Optional[str] = pydantic.Field(default=None)
    """
    original_key is used for renaming a key to something else. This is optional.
    """

    key: typing.Optional[str] = pydantic.Field(default=None)
    """
    This is the desired key name for the tag. If a tag key is being renamed, this is what it will be renamed
    to. Otherwise, this key name will be used when creating or updating a tag.
    """

    original_value: typing.Optional[str] = None
    value: typing.Optional[str] = None
    tag_action: ResourceTagChangeModelTagAction

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
