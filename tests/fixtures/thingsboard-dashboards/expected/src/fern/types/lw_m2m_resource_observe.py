

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class LwM2MResourceObserve(UniversalBaseModel):
    id: typing.Optional[int] = pydantic.Field(default=None)
    """
    LwM2M Resource Observe id.
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    LwM2M Resource Observe name.
    """

    observe: typing.Optional[bool] = pydantic.Field(default=None)
    """
    LwM2M Resource Observe observe.
    """

    attribute: typing.Optional[bool] = pydantic.Field(default=None)
    """
    LwM2M Resource Observe attribute.
    """

    telemetry: typing.Optional[bool] = pydantic.Field(default=None)
    """
    LwM2M Resource Observe telemetry.
    """

    key_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="keyName"),
        pydantic.Field(alias="keyName", description="LwM2M Resource Observe key name."),
    ] = None
    """
    LwM2M Resource Observe key name.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
