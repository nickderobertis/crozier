

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .quality_nsr_experimental_nsr_team_scoring_signal import QualityNsrExperimentalNsrTeamScoringSignal


class QualityNsrExperimentalNsrTeamData(UniversalBaseModel):
    """
    Experimental NsrTeam data. This is a proto containing versioned signals which can be used to run live experiments. This proto will not be propagated to MDU shards, but it will be populated at query time by go/web-signal-joins inside the CompressedQualitySignals subproto of PerDocData proto. See go/0DayLEs for the design doc. Note how this is only meant to be used during LEs, it should *not* be used for launches.
    """

    versioned_signals: typing_extensions.Annotated[
        typing.Optional[typing.List[QualityNsrExperimentalNsrTeamScoringSignal]],
        FieldMetadata(alias="versionedSignals"),
        pydantic.Field(alias="versionedSignals"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
