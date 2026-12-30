

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ocean_locale_viewability import OceanLocaleViewability
from .ocean_volume_viewability_locale import OceanVolumeViewabilityLocale


class OceanVolumeViewability(UniversalBaseModel):
    deprecated_default_view_type: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="DEPRECATEDDefaultViewType"),
        pydantic.Field(alias="DEPRECATEDDefaultViewType"),
    ] = None
    default_viewability: typing_extensions.Annotated[
        typing.Optional[OceanLocaleViewability],
        FieldMetadata(alias="defaultViewability"),
        pydantic.Field(
            alias="defaultViewability", description="The viewability for any locale that is not explicitly listed."
        ),
    ] = None
    """
    The viewability for any locale that is not explicitly listed.
    """

    in_viewability_limbo: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="inViewabilityLimbo"),
        pydantic.Field(
            alias="inViewabilityLimbo",
            description="DEPRECATED: Viewability-Limbo was a state that prevented indexing from running if the viewability of a volume had dropped significantly. It was removed during viewability refactoring: http://go/viewability",
        ),
    ] = None
    """
    DEPRECATED: Viewability-Limbo was a state that prevented indexing from running if the viewability of a volume had dropped significantly. It was removed during viewability refactoring: http://go/viewability
    """

    locale: typing.Optional[typing.List[OceanVolumeViewabilityLocale]] = None
    updated_by_indexer: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="updatedByIndexer"),
        pydantic.Field(
            alias="updatedByIndexer",
            description="Whether the volume viewability was updated by the indexer as opposed to a direct update in goovols. The absense of this bit will indicate to the indexer that it should not short-circuit indexing side effects that should occur when viewability changes.",
        ),
    ] = None
    """
    Whether the volume viewability was updated by the indexer as opposed to a direct update in goovols. The absense of this bit will indicate to the indexer that it should not short-circuit indexing side effects that should occur when viewability changes.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
