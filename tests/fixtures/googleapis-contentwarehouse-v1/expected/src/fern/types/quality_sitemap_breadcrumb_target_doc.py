

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class QualitySitemapBreadcrumbTargetDoc(UniversalBaseModel):
    count: typing.Optional[int] = pydantic.Field(default=None)
    """
    The number of web pages that contains the url in their breadcrumbs.
    """

    title: typing.Optional[str] = None
    url: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
