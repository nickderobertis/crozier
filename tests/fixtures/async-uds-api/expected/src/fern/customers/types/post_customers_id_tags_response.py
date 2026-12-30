

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...types.tag_model import TagModel


class PostCustomersIdTagsResponse(UniversalBaseModel):
    rows: typing.Optional[typing.List[TagModel]] = pydantic.Field(default=None)
    """
    List of tags.
    """

    total: typing.Optional[int] = pydantic.Field(default=None)
    """
    Tags total count.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
