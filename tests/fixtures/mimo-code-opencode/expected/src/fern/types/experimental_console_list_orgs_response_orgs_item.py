

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ExperimentalConsoleListOrgsResponseOrgsItem(UniversalBaseModel):
    account_id: typing_extensions.Annotated[str, FieldMetadata(alias="accountID"), pydantic.Field(alias="accountID")]
    account_email: typing_extensions.Annotated[
        str, FieldMetadata(alias="accountEmail"), pydantic.Field(alias="accountEmail")
    ]
    account_url: typing_extensions.Annotated[str, FieldMetadata(alias="accountUrl"), pydantic.Field(alias="accountUrl")]
    org_id: typing_extensions.Annotated[str, FieldMetadata(alias="orgID"), pydantic.Field(alias="orgID")]
    org_name: typing_extensions.Annotated[str, FieldMetadata(alias="orgName"), pydantic.Field(alias="orgName")]
    active: bool

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
