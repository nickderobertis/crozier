

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .repository_webref_preprocessing_original_names_original_name import (
    RepositoryWebrefPreprocessingOriginalNamesOriginalName,
)


class RepositoryWebrefPreprocessingOriginalNames(UniversalBaseModel):
    count: typing.Optional[int] = pydantic.Field(default=None)
    """
    The total number of original names that a normalized name has (all versions from all different sources).
    """

    name: typing.Optional[typing.List[RepositoryWebrefPreprocessingOriginalNamesOriginalName]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
