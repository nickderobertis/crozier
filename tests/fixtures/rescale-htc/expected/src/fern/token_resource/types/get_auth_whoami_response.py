

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata
from ...types.feature_flags_result import FeatureFlagsResult
from ...types.rescale_user import RescaleUser


class GetAuthWhoamiResponse(UniversalBaseModel):
    user: typing.Optional[RescaleUser] = None
    user_features: typing_extensions.Annotated[
        typing.Optional[typing.List[FeatureFlagsResult]],
        FieldMetadata(alias="userFeatures"),
        pydantic.Field(alias="userFeatures"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
