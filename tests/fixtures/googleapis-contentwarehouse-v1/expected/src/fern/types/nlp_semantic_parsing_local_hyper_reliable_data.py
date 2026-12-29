

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .nlp_semantic_parsing_local_hyper_reliable_data_gcid_syns_override import (
    NlpSemanticParsingLocalHyperReliableDataGcidSynsOverride,
)


class NlpSemanticParsingLocalHyperReliableData(UniversalBaseModel):
    """
    Message containing information about hyper-reliable categories. go/local-hyper-reliable
    """

    commodity_strength: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="commodityStrength"),
        pydantic.Field(
            alias="commodityStrength",
            description='Whether a location is a commodity (distance is an important metric), neutral or non-commodity (distance is not important). Commodity locations are "atm", "gas station", etc. Non-commodity locations are "restaurant", "hotel", etc, and all others are neutral. The value is 1 for commodity queries, 0 for non-commodity queries, no-value for neutral queries (when the field doesn\'t exist in the grammar). The reason it is a float is to prepare for future changes when we expand the signal value from discrete classes to a score, and the score will be in the range of [0,1].',
        ),
    ] = None
    """
    Whether a location is a commodity (distance is an important metric), neutral or non-commodity (distance is not important). Commodity locations are "atm", "gas station", etc. Non-commodity locations are "restaurant", "hotel", etc, and all others are neutral. The value is 1 for commodity queries, 0 for non-commodity queries, no-value for neutral queries (when the field doesn't exist in the grammar). The reason it is a float is to prepare for future changes when we expand the signal value from discrete classes to a score, and the score will be in the range of [0,1].
    """

    gcidsyns_override: typing_extensions.Annotated[
        typing.Optional[typing.List[NlpSemanticParsingLocalHyperReliableDataGcidSynsOverride]],
        FieldMetadata(alias="gcidsynsOverride"),
        pydantic.Field(alias="gcidsynsOverride"),
    ] = None
    hyper_reliable: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="hyperReliable"), pydantic.Field(alias="hyperReliable")
    ] = None
    retrieval_gcids: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="retrievalGcids"),
        pydantic.Field(
            alias="retrievalGcids",
            description="Categories used for retrieval and used in Artemis diversity tiers as restricts. See https://ariane.googleplex.com/launch/190585 for details.",
        ),
    ] = None
    """
    Categories used for retrieval and used in Artemis diversity tiers as restricts. See https://ariane.googleplex.com/launch/190585 for details.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
