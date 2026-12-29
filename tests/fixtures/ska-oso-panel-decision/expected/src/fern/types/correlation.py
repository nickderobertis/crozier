

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class Correlation(UniversalBaseModel):
    """
    Class to hold the spectral windows that will be produced by the correlator".

    :param spw_id: Integer identifying the spectral window within this CSP setup
    :param logical_fsp_ids: Frequency slice processors that will be used to produce this spectral window.
    :param zoom_factor: Integer (0-7) defining the zoom window to use. '0' means non-zoom i.e. standard continuum.
    :param centre_frequency: Centre frequency of the spectral window
    :param number_of_channels: Number of channels that the correlator will produce
    :param integration_time_ms: Averaging time after which the correlator will output a visibility
    """

    spw_id: int = pydantic.Field()
    """
    Integer identifying the spectral window within this CSP setup
    """

    logical_fsp_ids: typing.List[int] = pydantic.Field()
    """
    Frequency slice processors that will be used to produce this spectral window
    """

    zoom_factor: int = pydantic.Field()
    """
    Integer (0-7) defining the zoom window to use. '0' means non-zoom i.e. standard continuum
    """

    centre_frequency: float = pydantic.Field()
    """
    Centre frequency of the spectral window
    """

    number_of_channels: int = pydantic.Field()
    """
    Number of channels that the correlator will produce
    """

    integration_time_ms: float = pydantic.Field()
    """
    Averaging time in ms after which the correlator will output a visibility
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
