

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .correlation_spw_configuration import CorrelationSpwConfiguration
from .pst_spw_configuration import PstSpwConfiguration
from .quantity import Quantity


class Subband(UniversalBaseModel):
    """
    Class to hold sub-band

    :param band_5_tuning: Band 5 Tuning
    :param frequency_slice_offset: Optional Frequency Slice Offset in AstropyQuantity
    :param correlation_spws: List of Correlation Spws
    :param pst_spws: List of PST Spws
    """

    band5tuning: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="band_5_tuning"), pydantic.Field(alias="band_5_tuning")
    ] = None
    frequency_slice_offset: typing.Optional[Quantity] = None
    correlation_spws: typing.Optional[typing.List[CorrelationSpwConfiguration]] = None
    pst_spws: typing.Optional[typing.List[PstSpwConfiguration]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
