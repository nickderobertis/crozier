

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .region import Region


class Number(UniversalBaseModel):
    """
    ~
    """

    national_format: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="nationalFormat"),
        pydantic.Field(alias="nationalFormat", description="~"),
    ] = None
    """
    ~
    """

    number: typing.Optional[str] = pydantic.Field(default=None)
    """
    ~
    """

    region: typing.Optional[Region] = None
    send_email_on_create: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="sendEmailOnCreate"),
        pydantic.Field(alias="sendEmailOnCreate", description="~"),
    ] = None
    """
    ~
    """

    toll_free: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="tollFree"), pydantic.Field(alias="tollFree", description="~")
    ] = None
    """
    ~
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
