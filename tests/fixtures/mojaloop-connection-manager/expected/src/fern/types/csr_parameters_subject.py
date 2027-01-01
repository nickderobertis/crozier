

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class CsrParametersSubject(UniversalBaseModel):
    """
    CSR Subject
    """

    cn: typing_extensions.Annotated[
        str, FieldMetadata(alias="CN"), pydantic.Field(alias="CN", description="Common Name")
    ]
    """
    Common Name
    """

    e: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="E"), pydantic.Field(alias="E", description="email address")
    ] = None
    """
    email address
    """

    o: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="O"), pydantic.Field(alias="O", description="Organization")
    ] = None
    """
    Organization
    """

    ou: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="OU"), pydantic.Field(alias="OU", description="Organizational Unit")
    ] = None
    """
    Organizational Unit
    """

    c: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="C"), pydantic.Field(alias="C", description="Country")
    ] = None
    """
    Country
    """

    st: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="ST"), pydantic.Field(alias="ST", description="State")
    ] = None
    """
    State
    """

    l: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="L"), pydantic.Field(alias="L", description="Location")
    ] = None
    """
    Location
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
