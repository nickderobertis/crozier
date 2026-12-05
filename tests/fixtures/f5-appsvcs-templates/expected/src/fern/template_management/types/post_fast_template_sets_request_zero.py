

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class PostFastTemplateSetsRequestZero(UniversalBaseModel):
    """
    Install a previously uploaded zip archive as a template set
    """

    name: str = pydantic.Field()
    """
    The name of the Template Set to install (excluding the .zip extension).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
