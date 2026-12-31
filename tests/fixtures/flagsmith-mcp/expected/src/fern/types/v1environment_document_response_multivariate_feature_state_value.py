

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .v1environment_document_response_multivariate_feature_option import (
    V1EnvironmentDocumentResponseMultivariateFeatureOption,
)


class V1EnvironmentDocumentResponseMultivariateFeatureStateValue(UniversalBaseModel):
    """
    Represents a multivariate feature state value.
    """

    id: typing.Optional[int] = None
    mv_fs_value_uuid: typing.Optional[str] = None
    percentage_allocation: float
    multivariate_feature_option: V1EnvironmentDocumentResponseMultivariateFeatureOption

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
