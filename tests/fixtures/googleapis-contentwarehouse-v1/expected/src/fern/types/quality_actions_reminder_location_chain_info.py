

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .geostore_feature_id_proto import GeostoreFeatureIdProto


class QualityActionsReminderLocationChainInfo(UniversalBaseModel):
    """
    If LocationType is CHAIN, this is info about the chain.
    """

    chain_mid: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="chainMid"),
        pydantic.Field(alias="chainMid", description="The freebase mid of the chain entity."),
    ] = None
    """
    The freebase mid of the chain entity.
    """

    chain_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="chainName"),
        pydantic.Field(
            alias="chainName",
            description='The geostore.NameProto.text (corresponding to the user\'s language) at the time of reminder creation. In most cases, this is the same as name, but there may be corner cases where they differ, e.g. name: "bestbuy", chain_name: "Best Buy".',
        ),
    ] = None
    """
    The geostore.NameProto.text (corresponding to the user's language) at the time of reminder creation. In most cases, this is the same as name, but there may be corner cases where they differ, e.g. name: "bestbuy", chain_name: "Best Buy".
    """

    feature_id: typing_extensions.Annotated[
        typing.Optional[GeostoreFeatureIdProto],
        FieldMetadata(alias="featureId"),
        pydantic.Field(alias="featureId", description="The (corporate entity) chain's MapFacts feature id."),
    ] = None
    """
    The (corporate entity) chain's MapFacts feature id.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
