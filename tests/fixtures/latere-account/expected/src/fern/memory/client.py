

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.memory import Memory
from ..types.memory_change_scope import MemoryChangeScope
from ..types.memory_change_type import MemoryChangeType
from ..types.memory_forgotten_list import MemoryForgottenList
from ..types.memory_imported import MemoryImported
from ..types.memory_list import MemoryList
from ..types.memory_settings_changed import MemorySettingsChanged
from ..types.run import Run
from ..types.run_list import RunList
from ..types.run_undone import RunUndone
from .raw_client import AsyncRawMemoryClient, RawMemoryClient
from .types.memory_add_scope import MemoryAddScope
from .types.memory_add_type import MemoryAddType
from .types.memory_import_scope import MemoryImportScope
from .types.memory_ref_scope import MemoryRefScope
from .types.memory_settings_change_review import MemorySettingsChangeReview


OMIT = typing.cast(typing.Any, ...)


class MemoryClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawMemoryClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawMemoryClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawMemoryClient
        """
        return self._raw_client

    def list_memory(self, *, request_options: typing.Optional[RequestOptions] = None) -> MemoryList:
        """
        What Latere remembers about the caller, and their memory settings. `memories` holds every memory of the person's own scope, `you`, and of each of their projects, `project` with the project's id, without bodies; group them by `type` in the order of `limits.types`: Preferences, Profile, Topics, Areas and People. `projects` names the person's projects, for the Projects group. `more` is true when the folder holds more than one list reads, 2000 files. `limits` are the bounds a memory is held to and `import_prompt` the words a person runs in another assistant before an import, so no client restates either. Memory is kept for a person in their personal context; an organization's context is refused `memory_personal_only`.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MemoryList
            The settings and every memory.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.memory.list_memory()
        """
        _response = self._raw_client.list_memory(request_options=request_options)
        return _response.data

    def add_memory(
        self,
        *,
        description: str,
        body: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        project: typing.Optional[str] = OMIT,
        scope: typing.Optional[MemoryAddScope] = OMIT,
        type: typing.Optional[MemoryAddType] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Memory:
        """
        Saves one memory as the person typed it, with `source` `you`, in their own scope or, with `scope` `project` and `project`, in one of their projects. `type` is preference when absent. `name` is made from the description's first words when absent, and `id` from the name, the first one free in the scope. The scope's list is rebuilt before the answer.

        Parameters
        ----------
        description : str

        body : typing.Optional[str]

        name : typing.Optional[str]

        project : typing.Optional[str]
            The project's id, with `scope` `project`.

        scope : typing.Optional[MemoryAddScope]

        type : typing.Optional[MemoryAddType]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Memory
            The memory, with its body.

        Examples
        --------
        from fern.memory import MemoryAddType

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.memory.add_memory(
            description="Keep lists under five things.",
            type=MemoryAddType.PREFERENCE,
        )
        """
        _response = self._raw_client.add_memory(
            description=description,
            body=body,
            name=name,
            project=project,
            scope=scope,
            type=type,
            request_options=request_options,
        )
        return _response.data

    def forget_all_memory(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Deletes every memory of the person and of their projects for good, with what the trash held of them. A client asks the person to confirm first. The settings stay as they are.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.memory.forget_all_memory()
        """
        _response = self._raw_client.forget_all_memory(request_options=request_options)
        return _response.data

    def export_memory(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Iterator[bytes]:
        """
        A zip of every memory as Markdown files: `latere-memory/you/` and `latere-memory/projects/<project name>-<project id>/`, each with its `MEMORY.md` list and one file per memory, as Latere keeps them. A zip that stops before its end did not finish; ask again.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.Iterator[bytes]
            The zip.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.memory.export_memory()
        """
        with self._raw_client.export_memory(request_options=request_options) as r:
            yield from r.data

    def list_forgotten_memory(self, *, request_options: typing.Optional[RequestOptions] = None) -> MemoryForgottenList:
        """
        What conversations forgot in the last 30 days, newest first, each until `purges_at`. A memory the person deleted is gone for good and is not listed.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MemoryForgottenList
            What was forgotten.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.memory.list_forgotten_memory()
        """
        _response = self._raw_client.list_forgotten_memory(request_options=request_options)
        return _response.data

    def restore_memory(
        self,
        *,
        id: str,
        project: typing.Optional[str] = OMIT,
        scope: typing.Optional[MemoryRefScope] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Memory:
        """
        Brings a forgotten memory back where it was, and answers it. A memory of the same id saved since is `409` `memory_taken`: rename or delete it first.

        Parameters
        ----------
        id : str

        project : typing.Optional[str]

        scope : typing.Optional[MemoryRefScope]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Memory
            The restored memory, with its body.

        Examples
        --------
        from fern.memory import MemoryRefScope

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.memory.restore_memory(
            id="trains",
            scope=MemoryRefScope.YOU,
        )
        """
        _response = self._raw_client.restore_memory(
            id=id, project=project, scope=scope, request_options=request_options
        )
        return _response.data

    def import_memory(
        self,
        *,
        text: str,
        project: typing.Optional[str] = OMIT,
        scope: typing.Optional[MemoryImportScope] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> MemoryImported:
        """
        Saves what another assistant remembers, pasted as it answered `import_prompt`: one memory per line, `Group: what you remember`, where Group is Preference, Profile, Topic, Area, Person or Project; a group's label after the end of a sentence starts another memory, as a new line does, and a code block's fences are dropped. A line with no group is a topic, and a Project line a topic of the scope imported into. Each is saved with `source` `import`; a line the scope already holds is left out and counted in `skipped`. At most `limits.max_import_lines` lines are read.

        Parameters
        ----------
        text : str
            The other assistant's answer.

        project : typing.Optional[str]

        scope : typing.Optional[MemoryImportScope]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MemoryImported
            What was saved, and how many lines were left out.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.memory.import_memory(
            text="Preference: Keep lists under five things.\nPerson: Mia is my sister.",
        )
        """
        _response = self._raw_client.import_memory(
            text=text, project=project, scope=scope, request_options=request_options
        )
        return _response.data

    def read_project_memory(
        self, project: str, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Memory:
        """
        One memory of a project the person holds, with its body and its `checksum`, which `ETag` carries too. Only that project's conversations read it.

        Parameters
        ----------
        project : str
            The id of the project whose memory it is, `prj_` and 26 characters.

        id : str
            A memory's id in its scope, its file name without `.md`: lower-case letters, digits and `-`, at most 64 characters, as the list answers it.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Memory
            The memory, with its body.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.memory.read_project_memory(
            project="project",
            id="id",
        )
        """
        _response = self._raw_client.read_project_memory(project, id, request_options=request_options)
        return _response.data

    def delete_project_memory(
        self,
        project: str,
        id: str,
        *,
        if_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Deletes the memory for good, under `If-Match` when it is sent. Deleting a project deletes all of its memory.

        Parameters
        ----------
        project : str
            The id of the project whose memory it is, `prj_` and 26 characters.

        id : str
            A memory's id in its scope, its file name without `.md`: lower-case letters, digits and `-`, at most 64 characters, as the list answers it.

        if_match : typing.Optional[str]
            The checksum the memory had when you read it, quoted or bare. The change is refused `412` `memory_changed` when it has another.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.memory.delete_project_memory(
            project="project",
            id="id",
        )
        """
        _response = self._raw_client.delete_project_memory(
            project, id, if_match=if_match, request_options=request_options
        )
        return _response.data

    def update_project_memory(
        self,
        project_: str,
        id: str,
        *,
        if_match: typing.Optional[str] = None,
        body: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        project: typing.Optional[str] = OMIT,
        scope: typing.Optional[MemoryChangeScope] = OMIT,
        type: typing.Optional[MemoryChangeType] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Memory:
        """
        As a change of a memory of the person's own scope; `scope` `you` moves it out of the project to the person, where every conversation reads it.

        Parameters
        ----------
        project_ : str
            The id of the project whose memory it is, `prj_` and 26 characters.

        id : str
            A memory's id in its scope, its file name without `.md`: lower-case letters, digits and `-`, at most 64 characters, as the list answers it.

        if_match : typing.Optional[str]
            The checksum the memory had when you read it, quoted or bare. The change is refused `412` `memory_changed` when it has another.

        body : typing.Optional[str]

        description : typing.Optional[str]

        name : typing.Optional[str]

        project : typing.Optional[str]
            The project to move it to, with `scope` `project`.

        scope : typing.Optional[MemoryChangeScope]
            Where to move the memory.

        type : typing.Optional[MemoryChangeType]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Memory
            The memory, with its body.

        Examples
        --------
        from fern import FernApi, MemoryChangeScope

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.memory.update_project_memory(
            project_="project",
            id="id",
            scope=MemoryChangeScope.YOU,
        )
        """
        _response = self._raw_client.update_project_memory(
            project_,
            id,
            if_match=if_match,
            body=body,
            description=description,
            name=name,
            project=project,
            scope=scope,
            type=type,
            request_options=request_options,
        )
        return _response.data

    def update_memory_settings(
        self,
        *,
        chats: typing.Optional[bool] = OMIT,
        remember: typing.Optional[bool] = OMIT,
        review: typing.Optional[MemorySettingsChangeReview] = OMIT,
        sensitive: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> MemorySettingsChanged:
        """
        Turns Remember new things, Include sensitive topics and Search past chats on or off, and sets what happens to what tidying memory changes at night, `review`: `apply` to apply it and show the person, `ask` to hold it for their OK. A member left out stays as it is. With Remember new things off, conversations still use what is remembered and save nothing new, from their next save on. Sensitive topics are health conditions, religious beliefs, political opinions, sexual orientation, racial or ethnic origin, and union membership. Turning them off deletes, for good, every memory marked sensitive, and the answer says how many; a client asks the person to confirm first. With Search past chats on, a conversation can search and read the person's other conversations: in a project, only that project's, and outside one, only those in no project. Turning it off stops a conversation that is running from reading any more of them within a second.

        Parameters
        ----------
        chats : typing.Optional[bool]

        remember : typing.Optional[bool]

        review : typing.Optional[MemorySettingsChangeReview]

        sensitive : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MemorySettingsChanged
            The settings as they are now.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.memory.update_memory_settings(
            remember=False,
        )
        """
        _response = self._raw_client.update_memory_settings(
            chats=chats, remember=remember, review=review, sensitive=sensitive, request_options=request_options
        )
        return _response.data

    def read_memory(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Memory:
        """
        One memory of the person's own scope, with its body and its `checksum`, which `ETag` carries too.

        Parameters
        ----------
        id : str
            A memory's id in its scope, its file name without `.md`: lower-case letters, digits and `-`, at most 64 characters, as the list answers it.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Memory
            The memory, with its body.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.memory.read_memory(
            id="id",
        )
        """
        _response = self._raw_client.read_memory(id, request_options=request_options)
        return _response.data

    def delete_memory(
        self, id: str, *, if_match: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Deletes the memory for good, under `If-Match` when it is sent.

        Parameters
        ----------
        id : str
            A memory's id in its scope, its file name without `.md`: lower-case letters, digits and `-`, at most 64 characters, as the list answers it.

        if_match : typing.Optional[str]
            The checksum the memory had when you read it, quoted or bare. The change is refused `412` `memory_changed` when it has another.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.memory.delete_memory(
            id="id",
        )
        """
        _response = self._raw_client.delete_memory(id, if_match=if_match, request_options=request_options)
        return _response.data

    def update_memory(
        self,
        id: str,
        *,
        if_match: typing.Optional[str] = None,
        body: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        project: typing.Optional[str] = OMIT,
        scope: typing.Optional[MemoryChangeScope] = OMIT,
        type: typing.Optional[MemoryChangeType] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Memory:
        """
        Changes a memory's name, description, type or body, or moves it to a project with `scope` `project` and `project`; a member left out stays as it is. Send `If-Match` with the checksum you read to refuse the change, `412` `memory_changed`, when the memory changed since. A move gives the memory the first free id in its new scope and deletes it where it was.

        Parameters
        ----------
        id : str
            A memory's id in its scope, its file name without `.md`: lower-case letters, digits and `-`, at most 64 characters, as the list answers it.

        if_match : typing.Optional[str]
            The checksum the memory had when you read it, quoted or bare. The change is refused `412` `memory_changed` when it has another.

        body : typing.Optional[str]

        description : typing.Optional[str]

        name : typing.Optional[str]

        project : typing.Optional[str]
            The project to move it to, with `scope` `project`.

        scope : typing.Optional[MemoryChangeScope]
            Where to move the memory.

        type : typing.Optional[MemoryChangeType]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Memory
            The memory, with its body.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.memory.update_memory(
            id="id",
            description="Keep lists under four things.",
        )
        """
        _response = self._raw_client.update_memory(
            id,
            if_match=if_match,
            body=body,
            description=description,
            name=name,
            project=project,
            scope=scope,
            type=type,
            request_options=request_options,
        )
        return _response.data

    def list_runs(self, *, request_options: typing.Optional[RequestOptions] = None) -> RunList:
        """
        The runs of the caller's Always on items that change their memory, newest first, at most 50. Tidy memory runs at night, once for the person's own memory and once for each project with something new, and changes each scope's memory: it combines memories that say the same thing, settles ones that contradict each other, and removes ones that only recorded a finished task. `counts` are the memories each run added, updated and removed, applied or waiting, and how many wait for the person. A run under Ask me first, `review` `ask`, waits until the person applies or declines it; a change to a memory the person wrote waits under either mode. What still waits at `expires_at`, 7 days after the run ended, is declined. `state` is `running` until the run ends, then `applied`, `waiting`, `partly_applied`, `declined` or `undone`.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RunList
            The runs, without their texts.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.memory.list_runs()
        """
        _response = self._raw_client.list_runs(request_options=request_options)
        return _response.data

    def get_run(self, run: str, *, request_options: typing.Optional[RequestOptions] = None) -> Run:
        """
        One run with each memory it changed: `before` is the memory's file as it was and `after` as the run left it, each absent for a side there is none of, for a client to show the difference. `name` and `description` are the memory's after the change, or before it for one removed. `held` is `yours` for a change to a memory the person wrote, which waits for their OK whatever the review mode. A change's `state` is `applied`, `waiting`, `declined`, `changed_since` for one whose memory the person changed after the run read it, which was left as it is, or `undone`.

        Parameters
        ----------
        run : str
            A run's id, the id of the session it ran in, as the list answers it.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Run
            The run with its changes.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.memory.get_run(
            run="run",
        )
        """
        _response = self._raw_client.get_run(run, request_options=request_options)
        return _response.data

    def apply_run(
        self,
        run: str,
        *,
        changes: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Run:
        """
        The person's OK of the waiting changes `changes` names, every waiting one when it names none, a change to a memory they wrote included. A memory the person changed since the run read it is left as it is, its change `changed_since`. The scope's list is rebuilt before the answer.

        Parameters
        ----------
        run : str
            A run's id, the id of the session it ran in, as the list answers it.

        changes : typing.Optional[typing.Sequence[str]]
            The ids of the changes the decision names, every one it applies to when absent or empty.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Run
            The run as it is now, with its changes.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.memory.apply_run(
            run="run",
            changes=["trains"],
        )
        """
        _response = self._raw_client.apply_run(run, changes=changes, request_options=request_options)
        return _response.data

    def decline_run(
        self,
        run: str,
        *,
        changes: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Run:
        """
        The person's no to the waiting changes `changes` names, every waiting one when it names none. Nothing of the memory changes.

        Parameters
        ----------
        run : str
            A run's id, the id of the session it ran in, as the list answers it.

        changes : typing.Optional[typing.Sequence[str]]
            The ids of the changes the decision names, every one it applies to when absent or empty.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Run
            The run as it is now, with its changes.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.memory.decline_run(
            run="run",
        )
        """
        _response = self._raw_client.decline_run(run, changes=changes, request_options=request_options)
        return _response.data

    def undo_run(
        self,
        run: str,
        *,
        changes: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RunUndone:
        """
        Takes back the applied changes `changes` names, every applied one when it names none, from Storage's versions and trash: an added memory is removed, an updated one gets its text before the run back, and a removed one is restored. A memory the person changed after the run is left as it is and named in `moved_on`. The scope's list is rebuilt before the answer.

        Parameters
        ----------
        run : str
            A run's id, the id of the session it ran in, as the list answers it.

        changes : typing.Optional[typing.Sequence[str]]
            The ids of the changes the decision names, every one it applies to when absent or empty.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RunUndone
            The run as it is now, with its changes, and what was not undone.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.memory.undo_run(
            run="run",
            changes=["short-lists"],
        )
        """
        _response = self._raw_client.undo_run(run, changes=changes, request_options=request_options)
        return _response.data


class AsyncMemoryClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawMemoryClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawMemoryClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawMemoryClient
        """
        return self._raw_client

    async def list_memory(self, *, request_options: typing.Optional[RequestOptions] = None) -> MemoryList:
        """
        What Latere remembers about the caller, and their memory settings. `memories` holds every memory of the person's own scope, `you`, and of each of their projects, `project` with the project's id, without bodies; group them by `type` in the order of `limits.types`: Preferences, Profile, Topics, Areas and People. `projects` names the person's projects, for the Projects group. `more` is true when the folder holds more than one list reads, 2000 files. `limits` are the bounds a memory is held to and `import_prompt` the words a person runs in another assistant before an import, so no client restates either. Memory is kept for a person in their personal context; an organization's context is refused `memory_personal_only`.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MemoryList
            The settings and every memory.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.memory.list_memory()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_memory(request_options=request_options)
        return _response.data

    async def add_memory(
        self,
        *,
        description: str,
        body: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        project: typing.Optional[str] = OMIT,
        scope: typing.Optional[MemoryAddScope] = OMIT,
        type: typing.Optional[MemoryAddType] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Memory:
        """
        Saves one memory as the person typed it, with `source` `you`, in their own scope or, with `scope` `project` and `project`, in one of their projects. `type` is preference when absent. `name` is made from the description's first words when absent, and `id` from the name, the first one free in the scope. The scope's list is rebuilt before the answer.

        Parameters
        ----------
        description : str

        body : typing.Optional[str]

        name : typing.Optional[str]

        project : typing.Optional[str]
            The project's id, with `scope` `project`.

        scope : typing.Optional[MemoryAddScope]

        type : typing.Optional[MemoryAddType]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Memory
            The memory, with its body.

        Examples
        --------
        import asyncio

        from fern.memory import MemoryAddType

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.memory.add_memory(
                description="Keep lists under five things.",
                type=MemoryAddType.PREFERENCE,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.add_memory(
            description=description,
            body=body,
            name=name,
            project=project,
            scope=scope,
            type=type,
            request_options=request_options,
        )
        return _response.data

    async def forget_all_memory(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Deletes every memory of the person and of their projects for good, with what the trash held of them. A client asks the person to confirm first. The settings stay as they are.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.memory.forget_all_memory()


        asyncio.run(main())
        """
        _response = await self._raw_client.forget_all_memory(request_options=request_options)
        return _response.data

    async def export_memory(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.AsyncIterator[bytes]:
        """
        A zip of every memory as Markdown files: `latere-memory/you/` and `latere-memory/projects/<project name>-<project id>/`, each with its `MEMORY.md` list and one file per memory, as Latere keeps them. A zip that stops before its end did not finish; ask again.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.AsyncIterator[bytes]
            The zip.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.memory.export_memory()


        asyncio.run(main())
        """
        async with self._raw_client.export_memory(request_options=request_options) as r:
            async for _chunk in r.data:
                yield _chunk

    async def list_forgotten_memory(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> MemoryForgottenList:
        """
        What conversations forgot in the last 30 days, newest first, each until `purges_at`. A memory the person deleted is gone for good and is not listed.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MemoryForgottenList
            What was forgotten.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.memory.list_forgotten_memory()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_forgotten_memory(request_options=request_options)
        return _response.data

    async def restore_memory(
        self,
        *,
        id: str,
        project: typing.Optional[str] = OMIT,
        scope: typing.Optional[MemoryRefScope] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Memory:
        """
        Brings a forgotten memory back where it was, and answers it. A memory of the same id saved since is `409` `memory_taken`: rename or delete it first.

        Parameters
        ----------
        id : str

        project : typing.Optional[str]

        scope : typing.Optional[MemoryRefScope]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Memory
            The restored memory, with its body.

        Examples
        --------
        import asyncio

        from fern.memory import MemoryRefScope

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.memory.restore_memory(
                id="trains",
                scope=MemoryRefScope.YOU,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.restore_memory(
            id=id, project=project, scope=scope, request_options=request_options
        )
        return _response.data

    async def import_memory(
        self,
        *,
        text: str,
        project: typing.Optional[str] = OMIT,
        scope: typing.Optional[MemoryImportScope] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> MemoryImported:
        """
        Saves what another assistant remembers, pasted as it answered `import_prompt`: one memory per line, `Group: what you remember`, where Group is Preference, Profile, Topic, Area, Person or Project; a group's label after the end of a sentence starts another memory, as a new line does, and a code block's fences are dropped. A line with no group is a topic, and a Project line a topic of the scope imported into. Each is saved with `source` `import`; a line the scope already holds is left out and counted in `skipped`. At most `limits.max_import_lines` lines are read.

        Parameters
        ----------
        text : str
            The other assistant's answer.

        project : typing.Optional[str]

        scope : typing.Optional[MemoryImportScope]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MemoryImported
            What was saved, and how many lines were left out.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.memory.import_memory(
                text="Preference: Keep lists under five things.\nPerson: Mia is my sister.",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.import_memory(
            text=text, project=project, scope=scope, request_options=request_options
        )
        return _response.data

    async def read_project_memory(
        self, project: str, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Memory:
        """
        One memory of a project the person holds, with its body and its `checksum`, which `ETag` carries too. Only that project's conversations read it.

        Parameters
        ----------
        project : str
            The id of the project whose memory it is, `prj_` and 26 characters.

        id : str
            A memory's id in its scope, its file name without `.md`: lower-case letters, digits and `-`, at most 64 characters, as the list answers it.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Memory
            The memory, with its body.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.memory.read_project_memory(
                project="project",
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.read_project_memory(project, id, request_options=request_options)
        return _response.data

    async def delete_project_memory(
        self,
        project: str,
        id: str,
        *,
        if_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Deletes the memory for good, under `If-Match` when it is sent. Deleting a project deletes all of its memory.

        Parameters
        ----------
        project : str
            The id of the project whose memory it is, `prj_` and 26 characters.

        id : str
            A memory's id in its scope, its file name without `.md`: lower-case letters, digits and `-`, at most 64 characters, as the list answers it.

        if_match : typing.Optional[str]
            The checksum the memory had when you read it, quoted or bare. The change is refused `412` `memory_changed` when it has another.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.memory.delete_project_memory(
                project="project",
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_project_memory(
            project, id, if_match=if_match, request_options=request_options
        )
        return _response.data

    async def update_project_memory(
        self,
        project_: str,
        id: str,
        *,
        if_match: typing.Optional[str] = None,
        body: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        project: typing.Optional[str] = OMIT,
        scope: typing.Optional[MemoryChangeScope] = OMIT,
        type: typing.Optional[MemoryChangeType] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Memory:
        """
        As a change of a memory of the person's own scope; `scope` `you` moves it out of the project to the person, where every conversation reads it.

        Parameters
        ----------
        project_ : str
            The id of the project whose memory it is, `prj_` and 26 characters.

        id : str
            A memory's id in its scope, its file name without `.md`: lower-case letters, digits and `-`, at most 64 characters, as the list answers it.

        if_match : typing.Optional[str]
            The checksum the memory had when you read it, quoted or bare. The change is refused `412` `memory_changed` when it has another.

        body : typing.Optional[str]

        description : typing.Optional[str]

        name : typing.Optional[str]

        project : typing.Optional[str]
            The project to move it to, with `scope` `project`.

        scope : typing.Optional[MemoryChangeScope]
            Where to move the memory.

        type : typing.Optional[MemoryChangeType]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Memory
            The memory, with its body.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, MemoryChangeScope

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.memory.update_project_memory(
                project_="project",
                id="id",
                scope=MemoryChangeScope.YOU,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_project_memory(
            project_,
            id,
            if_match=if_match,
            body=body,
            description=description,
            name=name,
            project=project,
            scope=scope,
            type=type,
            request_options=request_options,
        )
        return _response.data

    async def update_memory_settings(
        self,
        *,
        chats: typing.Optional[bool] = OMIT,
        remember: typing.Optional[bool] = OMIT,
        review: typing.Optional[MemorySettingsChangeReview] = OMIT,
        sensitive: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> MemorySettingsChanged:
        """
        Turns Remember new things, Include sensitive topics and Search past chats on or off, and sets what happens to what tidying memory changes at night, `review`: `apply` to apply it and show the person, `ask` to hold it for their OK. A member left out stays as it is. With Remember new things off, conversations still use what is remembered and save nothing new, from their next save on. Sensitive topics are health conditions, religious beliefs, political opinions, sexual orientation, racial or ethnic origin, and union membership. Turning them off deletes, for good, every memory marked sensitive, and the answer says how many; a client asks the person to confirm first. With Search past chats on, a conversation can search and read the person's other conversations: in a project, only that project's, and outside one, only those in no project. Turning it off stops a conversation that is running from reading any more of them within a second.

        Parameters
        ----------
        chats : typing.Optional[bool]

        remember : typing.Optional[bool]

        review : typing.Optional[MemorySettingsChangeReview]

        sensitive : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MemorySettingsChanged
            The settings as they are now.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.memory.update_memory_settings(
                remember=False,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_memory_settings(
            chats=chats, remember=remember, review=review, sensitive=sensitive, request_options=request_options
        )
        return _response.data

    async def read_memory(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Memory:
        """
        One memory of the person's own scope, with its body and its `checksum`, which `ETag` carries too.

        Parameters
        ----------
        id : str
            A memory's id in its scope, its file name without `.md`: lower-case letters, digits and `-`, at most 64 characters, as the list answers it.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Memory
            The memory, with its body.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.memory.read_memory(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.read_memory(id, request_options=request_options)
        return _response.data

    async def delete_memory(
        self, id: str, *, if_match: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Deletes the memory for good, under `If-Match` when it is sent.

        Parameters
        ----------
        id : str
            A memory's id in its scope, its file name without `.md`: lower-case letters, digits and `-`, at most 64 characters, as the list answers it.

        if_match : typing.Optional[str]
            The checksum the memory had when you read it, quoted or bare. The change is refused `412` `memory_changed` when it has another.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.memory.delete_memory(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_memory(id, if_match=if_match, request_options=request_options)
        return _response.data

    async def update_memory(
        self,
        id: str,
        *,
        if_match: typing.Optional[str] = None,
        body: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        project: typing.Optional[str] = OMIT,
        scope: typing.Optional[MemoryChangeScope] = OMIT,
        type: typing.Optional[MemoryChangeType] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Memory:
        """
        Changes a memory's name, description, type or body, or moves it to a project with `scope` `project` and `project`; a member left out stays as it is. Send `If-Match` with the checksum you read to refuse the change, `412` `memory_changed`, when the memory changed since. A move gives the memory the first free id in its new scope and deletes it where it was.

        Parameters
        ----------
        id : str
            A memory's id in its scope, its file name without `.md`: lower-case letters, digits and `-`, at most 64 characters, as the list answers it.

        if_match : typing.Optional[str]
            The checksum the memory had when you read it, quoted or bare. The change is refused `412` `memory_changed` when it has another.

        body : typing.Optional[str]

        description : typing.Optional[str]

        name : typing.Optional[str]

        project : typing.Optional[str]
            The project to move it to, with `scope` `project`.

        scope : typing.Optional[MemoryChangeScope]
            Where to move the memory.

        type : typing.Optional[MemoryChangeType]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Memory
            The memory, with its body.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.memory.update_memory(
                id="id",
                description="Keep lists under four things.",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_memory(
            id,
            if_match=if_match,
            body=body,
            description=description,
            name=name,
            project=project,
            scope=scope,
            type=type,
            request_options=request_options,
        )
        return _response.data

    async def list_runs(self, *, request_options: typing.Optional[RequestOptions] = None) -> RunList:
        """
        The runs of the caller's Always on items that change their memory, newest first, at most 50. Tidy memory runs at night, once for the person's own memory and once for each project with something new, and changes each scope's memory: it combines memories that say the same thing, settles ones that contradict each other, and removes ones that only recorded a finished task. `counts` are the memories each run added, updated and removed, applied or waiting, and how many wait for the person. A run under Ask me first, `review` `ask`, waits until the person applies or declines it; a change to a memory the person wrote waits under either mode. What still waits at `expires_at`, 7 days after the run ended, is declined. `state` is `running` until the run ends, then `applied`, `waiting`, `partly_applied`, `declined` or `undone`.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RunList
            The runs, without their texts.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.memory.list_runs()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_runs(request_options=request_options)
        return _response.data

    async def get_run(self, run: str, *, request_options: typing.Optional[RequestOptions] = None) -> Run:
        """
        One run with each memory it changed: `before` is the memory's file as it was and `after` as the run left it, each absent for a side there is none of, for a client to show the difference. `name` and `description` are the memory's after the change, or before it for one removed. `held` is `yours` for a change to a memory the person wrote, which waits for their OK whatever the review mode. A change's `state` is `applied`, `waiting`, `declined`, `changed_since` for one whose memory the person changed after the run read it, which was left as it is, or `undone`.

        Parameters
        ----------
        run : str
            A run's id, the id of the session it ran in, as the list answers it.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Run
            The run with its changes.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.memory.get_run(
                run="run",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_run(run, request_options=request_options)
        return _response.data

    async def apply_run(
        self,
        run: str,
        *,
        changes: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Run:
        """
        The person's OK of the waiting changes `changes` names, every waiting one when it names none, a change to a memory they wrote included. A memory the person changed since the run read it is left as it is, its change `changed_since`. The scope's list is rebuilt before the answer.

        Parameters
        ----------
        run : str
            A run's id, the id of the session it ran in, as the list answers it.

        changes : typing.Optional[typing.Sequence[str]]
            The ids of the changes the decision names, every one it applies to when absent or empty.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Run
            The run as it is now, with its changes.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.memory.apply_run(
                run="run",
                changes=["trains"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.apply_run(run, changes=changes, request_options=request_options)
        return _response.data

    async def decline_run(
        self,
        run: str,
        *,
        changes: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Run:
        """
        The person's no to the waiting changes `changes` names, every waiting one when it names none. Nothing of the memory changes.

        Parameters
        ----------
        run : str
            A run's id, the id of the session it ran in, as the list answers it.

        changes : typing.Optional[typing.Sequence[str]]
            The ids of the changes the decision names, every one it applies to when absent or empty.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Run
            The run as it is now, with its changes.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.memory.decline_run(
                run="run",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.decline_run(run, changes=changes, request_options=request_options)
        return _response.data

    async def undo_run(
        self,
        run: str,
        *,
        changes: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RunUndone:
        """
        Takes back the applied changes `changes` names, every applied one when it names none, from Storage's versions and trash: an added memory is removed, an updated one gets its text before the run back, and a removed one is restored. A memory the person changed after the run is left as it is and named in `moved_on`. The scope's list is rebuilt before the answer.

        Parameters
        ----------
        run : str
            A run's id, the id of the session it ran in, as the list answers it.

        changes : typing.Optional[typing.Sequence[str]]
            The ids of the changes the decision names, every one it applies to when absent or empty.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RunUndone
            The run as it is now, with its changes, and what was not undone.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.memory.undo_run(
                run="run",
                changes=["short-lists"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.undo_run(run, changes=changes, request_options=request_options)
        return _response.data
