

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class RepositoryWebrefNameScores(UniversalBaseModel):
    """
    Represents some name-specific scores. (Unlike EntityNameScore, these scores are independent of the entities the name is associated with). These scores are available for each name as well as for each name/source. Next available tag: 31.
    """

    complete_world_volume: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="completeWorldVolume"),
        pydantic.Field(
            alias="completeWorldVolume",
            description='Approximates volume of this name including entities we don\'t have in our set. This is useful to estimate the size of the "open world". For example, this field can be equal to the total number of clicks for the query. Note that for now, we ignore the number of clicks but just use the idf if available.',
        ),
    ] = None
    """
    Approximates volume of this name including entities we don't have in our set. This is useful to estimate the size of the "open world". For example, this field can be equal to the total number of clicks for the query. Note that for now, we ignore the number of clicks but just use the idf if available.
    """

    context_fringe_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="contextFringeScore"),
        pydantic.Field(
            alias="contextFringeScore",
            description="The fringe score in [0, 1] for this context name. This is only populated for full-query context names.",
        ),
    ] = None
    """
    The fringe score in [0, 1] for this context name. This is only populated for full-query context names.
    """

    context_weight: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="contextWeight"),
        pydantic.Field(alias="contextWeight", description="The amount of evidence available for this context name."),
    ] = None
    """
    The amount of evidence available for this context name.
    """

    idf_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="idfScore"),
        pydantic.Field(alias="idfScore", description="The idf of this name."),
    ] = None
    """
    The idf of this name.
    """

    open_world_volume_modifier: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="openWorldVolumeModifier"),
        pydantic.Field(
            alias="openWorldVolumeModifier",
            description="'Raw' open world is computed based on ngram count data. For some names however, we modify the open world based on entities associated with them. This field contains the additive open world modifier. open_world_volume = raw open world + open_world_volume_modifier",
        ),
    ] = None
    """
    'Raw' open world is computed based on ngram count data. For some names however, we modify the open world based on entities associated with them. This field contains the additive open world modifier. open_world_volume = raw open world + open_world_volume_modifier
    """

    total_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="totalScore"),
        pydantic.Field(
            alias="totalScore",
            description="The total score of that name/source. It describes how much data we have for that name/source. It can for example be the sum of all the entity scores for this name.",
        ),
    ] = None
    """
    The total score of that name/source. It describes how much data we have for that name/source. It can for example be the sum of all the entity scores for this name.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
