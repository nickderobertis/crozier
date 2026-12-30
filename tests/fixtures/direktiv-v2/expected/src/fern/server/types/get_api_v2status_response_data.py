

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata


class GetApiV2StatusResponseData(UniversalBaseModel):
    version: typing.Optional[str] = pydantic.Field(default=None)
    """
    a unique string that represent id of the variable
    """

    is_enterprise: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isEnterprise"),
        pydantic.Field(alias="isEnterprise", description="indicates if the backend is an enterprise installation"),
    ] = None
    """
    indicates if the backend is an enterprise installation
    """

    requires_auth: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="requiresAuth"),
        pydantic.Field(
            alias="requiresAuth", description="indicates if the backend requires auth token to authenticate requests"
        ),
    ] = None
    """
    indicates if the backend requires auth token to authenticate requests
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
