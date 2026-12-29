

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class SiteStats(UniversalBaseModel):
    """
    Statistics for the site
    """

    server_time: typing.Optional[str] = None
    registered_users: typing.Optional[int] = None
    active_users1day: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="active_users_1_day"), pydantic.Field(alias="active_users_1_day")
    ] = None
    active_users7day: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="active_users_7_day"), pydantic.Field(alias="active_users_7_day")
    ] = None
    active_users30day: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="active_users_30_day"), pydantic.Field(alias="active_users_30_day")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
