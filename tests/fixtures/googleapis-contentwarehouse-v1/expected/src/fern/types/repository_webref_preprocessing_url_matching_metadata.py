

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .repository_webref_preprocessing_url_source_info import RepositoryWebrefPreprocessingUrlSourceInfo


class RepositoryWebrefPreprocessingUrlMatchingMetadata(UniversalBaseModel):
    """
    Proto with metadata related to why a particular cdoc was selected for an entityjoin.
    """

    source: typing.Optional[typing.List[RepositoryWebrefPreprocessingUrlSourceInfo]] = pydantic.Field(default=None)
    """
    The sources the url was suggested by.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
