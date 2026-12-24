

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata


class GetAdminAnalyticsUserGrowthResponseItem(UniversalBaseModel):
    month: typing.Optional[str] = None
    total_users: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="totalUsers"), pydantic.Field(alias="totalUsers")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
