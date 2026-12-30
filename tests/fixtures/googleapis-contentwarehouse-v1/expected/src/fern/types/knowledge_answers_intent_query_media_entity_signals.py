

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class KnowledgeAnswersIntentQueryMediaEntitySignals(UniversalBaseModel):
    """
    Signals about the media entity.
    """

    artist_title: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="artistTitle"),
        pydantic.Field(
            alias="artistTitle",
            description='For songs, this is the name of the primary artist, i.e. "Shallow" would "Lady Gaga" set.',
        ),
    ] = None
    """
    For songs, this is the name of the primary artist, i.e. "Shallow" would "Lady Gaga" set.
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    Name of the media entity, i.e. "Lady Gaga".
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
