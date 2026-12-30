

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class Stock(UniversalBaseModel):
    id: str = pydantic.Field()
    """
    System ID
    """

    code: str = pydantic.Field()
    """
    Stock Code
    """

    description: typing.Optional[str] = None
    driver_config: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="driverConfig"), pydantic.Field(alias="driverConfig")
    ] = None
    driver_uuid: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="driverUuid"), pydantic.Field(alias="driverUuid")
    ] = None
    location: typing.Optional[str] = None
    owner: typing.Optional[str] = None
    priority: typing.Optional[int] = None
    responsible_contact_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="responsibleContactId"), pydantic.Field(alias="responsibleContactId")
    ] = None
    commissioning_system: typing_extensions.Annotated[
        bool, FieldMetadata(alias="commissioningSystem"), pydantic.Field(alias="commissioningSystem")
    ]
    status: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
