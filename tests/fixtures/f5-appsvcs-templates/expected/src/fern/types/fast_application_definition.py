

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .parameters_definition import ParametersDefinition


class FastApplicationDefinition(UniversalBaseModel):
    """
    Application Definition.
    """

    name: str = pydantic.Field()
    """
    Must be valid Template in the system.
    """

    parameters: ParametersDefinition
    allow_overwrite: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="allowOverwrite"),
        pydantic.Field(
            alias="allowOverwrite",
            description="Do not error if an Application with the same name already exists in the tenant.",
        ),
    ] = None
    """
    Do not error if an Application with the same name already exists in the tenant.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
