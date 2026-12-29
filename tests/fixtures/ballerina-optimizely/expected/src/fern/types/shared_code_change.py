

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .shared_code_change_type import SharedCodeChangeType


class SharedCodeChange(UniversalBaseModel):
    async_: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="async"),
        pydantic.Field(
            alias="async",
            description="Indicates whether or not to execute the change asyncronously. If true, src will be returned in the response. Otherwise, it will be not included.",
        ),
    ] = None
    """
    Indicates whether or not to execute the change asyncronously. If true, src will be returned in the response. Otherwise, it will be not included.
    """

    dependencies: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    A list of dependent change IDs that must happen before this change
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The ID of the change
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    Name of the change
    """

    selector: typing.Optional[str] = pydantic.Field(default=None)
    """
    CSS selector to determine where changes are applied. Required for changes of type 'custom_css'.
    """

    src: typing.Optional[str] = pydantic.Field(default=None)
    """
    The path to the change payload on the CDN. Only present if 'async' is True.
    """

    type: SharedCodeChangeType = pydantic.Field()
    """
    The type of this change.
    """

    value: str = pydantic.Field()
    """
    The value for the change can be JavaScript or CSS as a string.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
