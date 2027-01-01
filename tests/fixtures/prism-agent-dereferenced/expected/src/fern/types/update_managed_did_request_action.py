

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .action_type import ActionType
from .managed_did_key_template import ManagedDidKeyTemplate
from .patch_context_action import PatchContextAction
from .remove_entry_by_id import RemoveEntryById
from .service import Service
from .update_managed_did_service_action import UpdateManagedDidServiceAction


class UpdateManagedDidRequestAction(UniversalBaseModel):
    """
    A list of actions to perform on DID document.
    The field `addKey`, `removeKey`, `addService`, `removeService`, `updateService`, `patchContext` must corresponds to
    the `actionType` specified. For example, `addKey` must be present when `actionType` is `ADD_KEY`.
    """

    action_type: typing_extensions.Annotated[
        ActionType, FieldMetadata(alias="actionType"), pydantic.Field(alias="actionType")
    ]
    add_key: typing_extensions.Annotated[
        typing.Optional[ManagedDidKeyTemplate], FieldMetadata(alias="addKey"), pydantic.Field(alias="addKey")
    ] = None
    remove_key: typing_extensions.Annotated[
        typing.Optional[RemoveEntryById], FieldMetadata(alias="removeKey"), pydantic.Field(alias="removeKey")
    ] = None
    add_service: typing_extensions.Annotated[
        typing.Optional[Service], FieldMetadata(alias="addService"), pydantic.Field(alias="addService")
    ] = None
    remove_service: typing_extensions.Annotated[
        typing.Optional[RemoveEntryById], FieldMetadata(alias="removeService"), pydantic.Field(alias="removeService")
    ] = None
    update_service: typing_extensions.Annotated[
        typing.Optional[UpdateManagedDidServiceAction],
        FieldMetadata(alias="updateService"),
        pydantic.Field(alias="updateService"),
    ] = None
    patch_context: typing_extensions.Annotated[
        typing.Optional[PatchContextAction], FieldMetadata(alias="patchContext"), pydantic.Field(alias="patchContext")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
