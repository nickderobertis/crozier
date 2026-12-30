

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class UserLicense(UniversalBaseModel):
    activated_at: typing_extensions.Annotated[
        dt.datetime,
        FieldMetadata(alias="activatedAt"),
        pydantic.Field(alias="activatedAt", description="Activation date"),
    ]
    """
    Activation date
    """

    activation_key: typing_extensions.Annotated[
        str, FieldMetadata(alias="activationKey"), pydantic.Field(alias="activationKey", description="Activation key")
    ]
    """
    Activation key
    """

    license_key: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="licenseKey"),
        pydantic.Field(alias="licenseKey", description="License key (format: /^IM(SV|CL)(-[\\dA-Za-z]{4}){8}$/)"),
    ]
    """
    License key (format: /^IM(SV|CL)(-[\\dA-Za-z]{4}){8}$/)
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
