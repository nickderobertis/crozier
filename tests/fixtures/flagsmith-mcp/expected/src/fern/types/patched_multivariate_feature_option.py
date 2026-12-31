

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .patched_multivariate_feature_option_type import PatchedMultivariateFeatureOptionType


class PatchedMultivariateFeatureOption(UniversalBaseModel):
    id: typing.Optional[int] = None
    uuid_: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="uuid"), pydantic.Field(alias="uuid")
    ] = None
    type: typing.Optional[PatchedMultivariateFeatureOptionType] = None
    integer_value: typing.Optional[int] = None
    string_value: typing.Optional[str] = None
    boolean_value: typing.Optional[bool] = None
    default_percentage_allocation: typing.Optional[float] = None
    feature: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
