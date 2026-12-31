

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class Dfsp(UniversalBaseModel):
    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    DFSP identifier on Hub
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    Informal name
    """

    monetary_zone_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="monetaryZoneId"),
        pydantic.Field(alias="monetaryZoneId", description="The monetary Zone"),
    ] = None
    """
    The monetary Zone
    """

    is_proxy: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="isProxy"), pydantic.Field(alias="isProxy", description="Proxy flag")
    ] = None
    """
    Proxy flag
    """

    security_group: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="securityGroup"),
        pydantic.Field(alias="securityGroup", description="DFSP Security group"),
    ] = None
    """
    DFSP Security group
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
