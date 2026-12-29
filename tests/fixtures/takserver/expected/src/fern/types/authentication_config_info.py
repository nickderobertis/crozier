

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AuthenticationConfigInfo(UniversalBaseModel):
    url: typing.Optional[str] = None
    user_string: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="userString"), pydantic.Field(alias="userString")
    ] = None
    update_interval: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="updateInterval"), pydantic.Field(alias="updateInterval")
    ] = None
    group_prefix: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="groupPrefix"), pydantic.Field(alias="groupPrefix")
    ] = None
    service_account_dn: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="serviceAccountDN"), pydantic.Field(alias="serviceAccountDN")
    ] = None
    service_account_credential: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="serviceAccountCredential"),
        pydantic.Field(alias="serviceAccountCredential"),
    ] = None
    group_base_rdn: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="groupBaseRDN"), pydantic.Field(alias="groupBaseRDN")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
