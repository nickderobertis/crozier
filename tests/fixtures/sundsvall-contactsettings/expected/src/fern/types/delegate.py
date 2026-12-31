

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .filter import Filter


class Delegate(UniversalBaseModel):
    """
    Delegate model
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    ID of the delegate
    """

    principal_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="principalId"),
        pydantic.Field(alias="principalId", description="Contact setting ID of the delegate principal (owner)"),
    ] = None
    """
    Contact setting ID of the delegate principal (owner)
    """

    agent_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="agentId"),
        pydantic.Field(alias="agentId", description="Contact setting ID of the delegate agent (performer)"),
    ] = None
    """
    Contact setting ID of the delegate agent (performer)
    """

    created: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Timestamp when delegate was created
    """

    modified: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Timestamp when delegate was last modified
    """

    filters: typing.Optional[typing.List[Filter]] = pydantic.Field(default=None)
    """
    The delegate filters.
    If more than one filter exists, there will be an implicit OR-condition between the filters.
    I.e. at least one filter must evaluate to true in order to delegate anything.
    At least one filter must exist on a delegate. If everything should be delegated, a MATCH_ALL_RULE can be used (see: Rule-model)
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
