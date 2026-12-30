

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .repository_annotations_rdfa_crumb import RepositoryAnnotationsRdfaCrumb


class RepositoryAnnotationsRdfaBreadcrumbs(UniversalBaseModel):
    crumb: typing.Optional[typing.List[RepositoryAnnotationsRdfaCrumb]] = pydantic.Field(default=None)
    """
    Each crumb represents one link of the breadcrumb chain.
    """

    url: typing.Optional[str] = pydantic.Field(default=None)
    """
    The URL of the document from which this breadcrumb trail was extracted.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
