

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class RepositoryWebrefExtendedEntityNameScore(UniversalBaseModel):
    """
    Used to store region-specific score ratio per entity. Next available tag: 4.
    """

    domain: typing.Optional[str] = pydantic.Field(default=None)
    """
    The domain name of the website, e.g. "play.google.com".
    """

    region: typing.Optional[str] = pydantic.Field(default=None)
    """
    The region in the III standard (http://go/iii). Eg. "US", "GB"
    """

    score_ratio: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="scoreRatio"),
        pydantic.Field(
            alias="scoreRatio", description="Score ratio for the entity, same as the EntityNameScore score ratio."
        ),
    ] = None
    """
    Score ratio for the entity, same as the EntityNameScore score ratio.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
