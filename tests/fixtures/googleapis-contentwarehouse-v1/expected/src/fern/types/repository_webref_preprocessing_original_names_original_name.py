

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class RepositoryWebrefPreprocessingOriginalNamesOriginalName(UniversalBaseModel):
    count: typing.Optional[int] = pydantic.Field(default=None)
    """
    The total number of different sources from where this version of the original name comes from.
    """

    score: typing.Optional[float] = pydantic.Field(default=None)
    """
    Score estimating how good this original name is: - some sources are considered more authoritative than others (e.g. KG) - a name found in more sources is better.
    """

    source: typing.Optional[typing.List[int]] = pydantic.Field(default=None)
    """
    The sources this name comes from.
    """

    text: typing.Optional[str] = pydantic.Field(default=None)
    """
    One original name version.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
