

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class EnvironmentFeatureVersionRetrieve(UniversalBaseModel):
    created_at: typing.Optional[dt.datetime] = None
    updated_at: typing.Optional[dt.datetime] = None
    published: typing.Optional[bool] = None
    live_from: typing.Optional[dt.datetime] = None
    uuid_: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="uuid"), pydantic.Field(alias="uuid")
    ] = None
    is_live: typing.Optional[bool] = None
    published_by: typing.Optional[int] = None
    created_by: typing.Optional[int] = None
    description: typing.Optional[str] = None
    previous_version_uuid: typing.Optional[str] = None
    feature: typing.Optional[int] = None
    environment: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
