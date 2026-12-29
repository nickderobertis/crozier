

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class EntityReferenceRequest(UniversalBaseModel):
    """
    Cross-project entity reference.
    """

    project: typing.Optional[str] = pydantic.Field(default=None)
    """
    The project name. If unspecified, refers to the current project
    """

    name: str = pydantic.Field()
    """
    The entity name
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
