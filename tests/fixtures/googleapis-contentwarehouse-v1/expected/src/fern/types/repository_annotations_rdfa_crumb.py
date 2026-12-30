

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class RepositoryAnnotationsRdfaCrumb(UniversalBaseModel):
    """
    The information contained in a single crumb.
    """

    title: typing.Optional[str] = pydantic.Field(default=None)
    """
    The text that represented this crumb in the document.
    """

    url: typing.Optional[str] = pydantic.Field(default=None)
    """
    The URL linked from this crumb.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
