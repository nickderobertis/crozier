

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .release_name_variant import ReleaseNameVariant


class GeneratedReleaseNameVariants(UniversalBaseModel):
    include_episode_title: typing_extensions.Annotated[
        ReleaseNameVariant, FieldMetadata(alias="IncludeEpisodeTitle"), pydantic.Field(alias="IncludeEpisodeTitle")
    ]
    omit_episode_title: typing_extensions.Annotated[
        ReleaseNameVariant, FieldMetadata(alias="OmitEpisodeTitle"), pydantic.Field(alias="OmitEpisodeTitle")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
