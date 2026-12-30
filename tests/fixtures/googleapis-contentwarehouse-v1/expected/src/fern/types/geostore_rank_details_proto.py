

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .geostore_rank_details_proto_signal_mixer_type import GeostoreRankDetailsProtoSignalMixerType
from .geostore_rank_signal_proto import GeostoreRankSignalProto


class GeostoreRankDetailsProto(UniversalBaseModel):
    """
    This message is embedded within a FeatureProto. It has rank calculation details such as available rank signals and rank signal mixer used to compute final rank. For more details, see the Oyster Rank wiki page: http://wiki.corp.google.com/twiki/bin/view/Main/OysterRank
    """

    signal: typing.Optional[typing.List[GeostoreRankSignalProto]] = pydantic.Field(default=None)
    """
    A list of signals. Each one is extracted separately by a SignalExtractor.
    """

    signal_mixer_type: typing_extensions.Annotated[
        typing.Optional[GeostoreRankDetailsProtoSignalMixerType],
        FieldMetadata(alias="signalMixerType"),
        pydantic.Field(alias="signalMixerType", description="The signal mixer that was used to calculate the rank."),
    ] = None
    """
    The signal mixer that was used to calculate the rank.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
