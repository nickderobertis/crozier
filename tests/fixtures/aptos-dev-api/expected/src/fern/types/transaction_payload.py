

import typing

from .entry_function_payload import EntryFunctionPayload
from .module_bundle_payload import ModuleBundlePayload
from .script_payload import ScriptPayload
from .write_set_payload import WriteSetPayload

TransactionPayload = typing.Union[EntryFunctionPayload, ScriptPayload, ModuleBundlePayload, WriteSetPayload]
