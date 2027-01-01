

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ApplicationToken(UniversalBaseModel):
    access_token: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="accessToken"),
        pydantic.Field(alias="accessToken", description="Access token"),
    ] = None
    """
    Access token
    """

    token_scopes: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="tokenScopes"),
        pydantic.Field(alias="tokenScopes", description="Valid comma seperated scopes for the access token"),
    ] = None
    """
    Valid comma seperated scopes for the access token
    """

    validity_time: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="validityTime"),
        pydantic.Field(alias="validityTime", description="Maximum validity time for the access token"),
    ] = None
    """
    Maximum validity time for the access token
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
