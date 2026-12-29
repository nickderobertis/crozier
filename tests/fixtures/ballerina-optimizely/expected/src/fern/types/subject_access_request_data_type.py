

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SubjectAccessRequestDataType(enum.StrEnum):
    """
    <p>The type of data to be accessed or deleted. The two options are:</p>

    <ul>
        <li><code>user</code> - End users (also known as <em>Collaborators</em>) that are added to the accounts of our customers. A user can be a <a href="https://help.optimizely.com/Set_Up_Optimizely/Manage_collaborators_in_Optimizely_X" rel="internal"><u>collaborator</u></a> on multiple accounts.</li>
        <li><code>visitor</code> - Visitors who visit or use our customers’ websites, apps and other digital products. Optimizely stores visitor data to calculate experiment results and to tailor content.</li>
    </ul>
    """

    USER = "user"
    VISITOR = "visitor"

    def visit(self, user: typing.Callable[[], T_Result], visitor: typing.Callable[[], T_Result]) -> T_Result:
        if self is SubjectAccessRequestDataType.USER:
            return user()
        if self is SubjectAccessRequestDataType.VISITOR:
            return visitor()
