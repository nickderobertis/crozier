

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .application_id import ApplicationId


class ApplicationUsageResponseInnerUsedByApplicationListsInner(UniversalBaseModel):
    """
    The properties of the application List.
    """

    application_list_id: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="applicationListId"),
        pydantic.Field(alias="applicationListId", description="The ID of the application list."),
    ] = None
    """
    The ID of the application list.
    """

    used_by_rules: typing_extensions.Annotated[
        typing.Optional[typing.List[int]],
        FieldMetadata(alias="usedByRules"),
        pydantic.Field(alias="usedByRules", description="The list of rule IDs that include the applications."),
    ] = None
    """
    The list of rule IDs that include the applications.
    """

    application_list_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="applicationListName"),
        pydantic.Field(alias="applicationListName", description="The descriptive label for the application list."),
    ] = None
    """
    The descriptive label for the application list.
    """

    application_ids: typing_extensions.Annotated[
        typing.Optional[typing.List[ApplicationId]],
        FieldMetadata(alias="applicationIds"),
        pydantic.Field(alias="applicationIds", description="The list of IDs for the applications."),
    ] = None
    """
    The list of IDs for the applications.
    """

    is_rule_associated: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isRuleAssociated"),
        pydantic.Field(
            alias="isRuleAssociated", description="Specifies whether the application list is associated with a rule."
        ),
    ] = None
    """
    Specifies whether the application list is associated with a rule.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
