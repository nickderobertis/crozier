

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class DavisProblemCategories(UniversalBaseModel):
    monitoring_unavailable: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="monitoringUnavailable"),
        pydantic.Field(alias="monitoringUnavailable"),
    ] = None
    availability: typing.Optional[bool] = None
    error: typing.Optional[bool] = None
    slowdown: typing.Optional[bool] = None
    resource: typing.Optional[bool] = None
    custom: typing.Optional[bool] = None
    info: typing.Optional[bool] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
