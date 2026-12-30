

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class SalaryComponent(UniversalBaseModel):
    """
    A named pay element, optionally tagged with a component type.
    """

    id: typing.Optional[int] = None
    name: typing.Optional[str] = None
    component_type: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="componentType"),
        pydantic.Field(alias="componentType", description="SalaryComponentType id."),
    ] = None
    """
    SalaryComponentType id.
    """

    details: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
