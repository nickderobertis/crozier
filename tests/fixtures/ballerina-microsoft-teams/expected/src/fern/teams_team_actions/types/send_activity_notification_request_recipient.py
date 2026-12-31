

import typing

from ...types.teamwork_notification_recipient import TeamworkNotificationRecipient

SendActivityNotificationRequestRecipient = typing.Union[
    TeamworkNotificationRecipient, typing.Optional[typing.Dict[str, typing.Any]]
]
