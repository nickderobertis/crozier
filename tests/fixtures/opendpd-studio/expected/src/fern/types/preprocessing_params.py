

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .preprocessing_params_normalize import PreprocessingParamsNormalize


class PreprocessingParams(UniversalBaseModel):
    """
    User-confirmed preprocessing; applied by ``opendpd.core.preprocess``.
    """

    delay_samples: typing.Optional[float] = None
    gain_db: typing.Optional[float] = None
    interpolate_non_finite: typing.Optional[bool] = None
    normalize: typing.Optional[PreprocessingParamsNormalize] = None
    phase_deg: typing.Optional[float] = None
    remove_outliers: typing.Optional[bool] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
