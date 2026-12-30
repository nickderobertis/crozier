

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class RepositoryWebrefUniversalNgramData(UniversalBaseModel):
    """
    This proto is filled with n-gram data during model building.
    """

    idf: typing.Optional[float] = pydantic.Field(default=None)
    """
    IDF of the n-gram.
    """

    plural_prob: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="pluralProb"),
        pydantic.Field(
            alias="pluralProb",
            description="Probability that the n-gram is a plural form of a word. This information is extracted from SAFT annotations of queries. See HasPluralProperty().",
        ),
    ] = None
    """
    Probability that the n-gram is a plural form of a word. This information is extracted from SAFT annotations of queries. See HasPluralProperty().
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
