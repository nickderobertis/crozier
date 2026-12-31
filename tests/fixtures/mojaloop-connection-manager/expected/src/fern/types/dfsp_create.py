

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class DfspCreate(UniversalBaseModel):
    dfsp_id: typing_extensions.Annotated[
        str, FieldMetadata(alias="dfspId"), pydantic.Field(alias="dfspId", description="DFSP identifier on Hub")
    ]
    """
    DFSP identifier on Hub
    """

    name: str = pydantic.Field()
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

    fxp_currencies: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="fxpCurrencies"),
        pydantic.Field(alias="fxpCurrencies", description="List of FX currencies"),
    ] = None
    """
    List of FX currencies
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
        pydantic.Field(alias="securityGroup", description="OAuth role/group owner"),
    ] = None
    """
    OAuth role/group owner
    """

    email: typing.Optional[str] = pydantic.Field(default=None)
    """
    DFSP operator email address for sending invitation
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
