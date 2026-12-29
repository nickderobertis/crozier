

import typing

from .extract_agent_create_data_schema_zero_value import ExtractAgentCreateDataSchemaZeroValue

ExtractAgentCreateDataSchema = typing.Union[
    typing.Dict[str, typing.Optional[ExtractAgentCreateDataSchemaZeroValue]], str
]
