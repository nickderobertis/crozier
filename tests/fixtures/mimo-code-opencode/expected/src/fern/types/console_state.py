

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ConsoleState(UniversalBaseModel):
    console_managed_providers: typing_extensions.Annotated[
        typing.List[str],
        FieldMetadata(alias="consoleManagedProviders"),
        pydantic.Field(alias="consoleManagedProviders"),
    ]
    active_org_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="activeOrgName"), pydantic.Field(alias="activeOrgName")
    ] = None
    switchable_org_count: typing_extensions.Annotated[
        float, FieldMetadata(alias="switchableOrgCount"), pydantic.Field(alias="switchableOrgCount")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
