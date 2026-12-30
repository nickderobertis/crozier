

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class VbmConfigurationModel(UniversalBaseModel):
    vbm_enabled: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="vbmEnabled"), pydantic.Field(alias="vbmEnabled")
    ] = None
    chat_disabled: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="chatDisabled"), pydantic.Field(alias="chatDisabled")
    ] = None
    ism_strict_enforcing: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="ismStrictEnforcing"), pydantic.Field(alias="ismStrictEnforcing")
    ] = None
    ism_url: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="ismUrl"), pydantic.Field(alias="ismUrl")
    ] = None
    network_classification: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="networkClassification"),
        pydantic.Field(alias="networkClassification"),
    ] = None
    sadisabled: typing.Optional[bool] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
