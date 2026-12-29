

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .location import Location
from .ref_device import RefDevice


class Thing(UniversalBaseModel):
    id: str
    type: str
    sub_type: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="subType"), pydantic.Field(alias="subType")
    ] = None
    name: typing.Optional[str] = None
    alternative_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="alternativeName"), pydantic.Field(alias="alternativeName")
    ] = None
    description: typing.Optional[str] = None
    location: Location
    area: typing.Optional[typing.List[typing.List[typing.List[float]]]] = None
    ref_devices: typing_extensions.Annotated[
        typing.Optional[typing.List[RefDevice]], FieldMetadata(alias="refDevices"), pydantic.Field(alias="refDevices")
    ] = None
    tags: typing.Optional[typing.List[str]] = None
    tenant: str
    observed_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="observedAt"), pydantic.Field(alias="observedAt")
    ] = None
    valid_urn: typing_extensions.Annotated[
        typing.Optional[typing.List[str]], FieldMetadata(alias="validURN"), pydantic.Field(alias="validURN")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
