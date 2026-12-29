

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .nlp_saft_measure_type import NlpSaftMeasureType
from .nlp_saft_phrase import NlpSaftPhrase
from .proto2bridge_message_set import Proto2BridgeMessageSet


class NlpSaftMeasure(UniversalBaseModel):
    """
    Measures in the documents. This covers both time expressions as well as physical quantities.
    """

    canonical: typing.Optional[float] = pydantic.Field(default=None)
    """
    Canonical value for measurement.
    """

    granularity: typing.Optional[float] = pydantic.Field(default=None)
    """
    Granularity for measurement.
    """

    info: typing.Optional[Proto2BridgeMessageSet] = pydantic.Field(default=None)
    """
    Application-specific information about this measure.
    """

    phrase: typing.Optional[NlpSaftPhrase] = pydantic.Field(default=None)
    """
    Phrase containing the measure.
    """

    type: typing.Optional[NlpSaftMeasureType] = None
    unit: typing.Optional[str] = None
    value: typing.Optional[str] = pydantic.Field(default=None)
    """
    Measurement value and unit.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
