

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class RepositoryWebrefAnnotationDebugInfo(UniversalBaseModel):
    """
    Debug info about the concept annotations. Note that it might not be present in the output.
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    Only use for debugging, this should not be displayed to user or used for any kind of logic/processing.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
