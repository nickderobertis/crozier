

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.feature import Feature
from ..types.feature_collection_modification import FeatureCollectionModification
from ..types.feature_properties import FeatureProperties
from ..types.geometry import Geometry
from .raw_client import AsyncRawWriteFeaturesClient, RawWriteFeaturesClient
from .types.delete_feature_request_context import DeleteFeatureRequestContext
from .types.delete_features_request_context import DeleteFeaturesRequestContext
from .types.post_features_request_context import PostFeaturesRequestContext
from .types.post_features_request_cr import PostFeaturesRequestCr
from .types.post_features_request_e import PostFeaturesRequestE
from .types.post_features_request_ne import PostFeaturesRequestNe


OMIT = typing.cast(typing.Any, ...)


class WriteFeaturesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawWriteFeaturesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawWriteFeaturesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawWriteFeaturesClient
        """
        return self._raw_client

    def post_features(
        self,
        space_id: str,
        *,
        e: typing.Optional[PostFeaturesRequestE] = None,
        ne: typing.Optional[PostFeaturesRequestNe] = None,
        cr: typing.Optional[PostFeaturesRequestCr] = None,
        transactional: typing.Optional[bool] = None,
        prefix_id: typing.Optional[str] = None,
        context: typing.Optional[PostFeaturesRequestContext] = None,
        version_ref: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Optional[FeatureCollectionModification]:
        """
        This method allows to create, update and delete features. The behavior of the POST handler is controlled by three query parameters described in detail below. The name of the parameter reflects a condition to be matched. Its value reflects the corresponding action to be performed for this case.

        If no values are provided, the request is handled with the default values:

        ```

        ne=create&e=patch&transactional=true

        ```

        The three parameters and their possible values are:

        ### _ne_ - If Not Exists

        If no feature with the provided ID exists, or if the provided feature contains no ID, then one of the following actions can be used:

        * __create__  (default) - A new object is created.

        * __retain__ - No action is executed, allowing the execution of the batch operation to continue, even if the _transactional_ parameter is set to _true_.

        * __error__ - If no object with the provided ID exists, an error is raised, which would result in the whole batch operation to be aborted, if the _transactional_ parameter is set to _true_.

        ### _e_ - If Exists

        If an object with the provided ID exists, and _history_ is enabled for the space, there are 2 states which could be taken into account:

            1. The __ORIGIN__ state - the state that the client received and modified. The state is retrieved by using the value of the NS attribute _version_.

            2. The __HEAD__ state - the current state of the object in the space, including any changes applied to it in the meantime.


        The possible operations in detail:

        * __patch__  (default) - The feature object is handled as a _partial update object_. Therefore it could contain only the properties, which should be modified. Properties, which do not exist in the HEAD state of the object are inserted, the values for all existing properties are updated, unless the value of the property is set to _null_ , which will result in the property being removed from the object.

            If an _ORIGIN_ state is specified in the _partial update object_ and it is not the same as the _HEAD_ state, the patch is applied to the _HEAD_ state, but only in case that the differnce between _ORIGIN_ and _HEAD_ contains no conflicting changes( i.e. only different properties were modified ). Otherwise an error is raised, which will result in the batch operation being aborted, if the _transactional_ parameter is set to _true_.

        * __replace__ - If an object with the provided ID exists, it will be replaced with the provided feature object. If the _ORIGIN_ state is specified in the provided feature and differs from the _HEAD_ state, then a error is raised.

        * __merge__ - The provided feature object is handled as a full object version and not a partial update. If an _ORIGIN_ state is specified in the feature and it is not the same as the _HEAD_ state, the difference between the _ORIGIN_ state and provided version to the _HEAD_ state, but only in the case that the difference between _ORIGIN_ and _HEAD_ contains no conflicting changes. Otherwise an error is raised, which will result in the batch operation being aborted, if the _transactional_ parameter is set to _true_.

        * __delete__ - The feature with the provided is deleted.

        * __retain__ - The current state of the feature is retained and included in the response.

        * __error__ - Raises an error, if the object already exists.

        ### transactional - Transactional batch operation

        Defines, if modifying of the features, is executed as a single transactional batch operation (_true_:default) or as independent operations (_false_).
        There is a limit of 10 megs of data allowed for this operation.

        Parameters
        ----------
        space_id : str
            The unique identifier of the space.

        e : typing.Optional[PostFeaturesRequestE]
            The action to execute, when a feature with the provided ID exists. Default is _patch_.

        ne : typing.Optional[PostFeaturesRequestNe]
            The action to execute, when a feature with the provided ID does not exist or the feature contains no ID. Default is _create_.

        cr : typing.Optional[PostFeaturesRequestCr]
            The resolution strategy when a conflicting update of the same attribute occurs. To keep the value of the head state select _retain_. To overwrite the value of the head state select _replace_. To abort the entry update select _error_.

        transactional : typing.Optional[bool]
            Defines, if this is a transactional operation. Default is _true_.

        prefix_id : typing.Optional[str]
            If set all feature IDs are prefixed with the provided string.

        context : typing.Optional[PostFeaturesRequestContext]
            The context where the operation will be performed on a composite space.
            If not specified, the operation occurs based on the extension rules.
            For additional information, see Space.extends.

            Available context are:
            |Context|Description|
            |-------|-----------|
            |default|The default value if none is given. For composite spaces the operation occurs based on the extension rules. For normal spaces this is the only valid context.|
            |extension|The operation will be executed only in the extension and no operation will be performed in the extended space.|
            |super|Only applicable for read-operations. The operation will be executed only in the space being extended (super space).|

        version_ref : typing.Optional[str]
            The query parameter used to specify the target version reference when reading or writing features.
            A reference describes a target tag or a branch and/or a version within that target branch.

            Default is: `main:HEAD`

            <br>
            Version references have the following syntax:

            <br>
            `[<branchName (optional, default: main)>:][<version (optional, default: HEAD)>] | [<tagName> (optional)]`

            <br>
            The "main"-branch is pointing to the space itself as it has been created in the first place.
            Defining the branch as part of the reference only becomes necessary if further
            branches have been created for the space, which should be addressed by the ref.

            <br>
            Depending on the use-case it can be necessary to specify a range of versions rather than
            only one version. In such a case the version part of the Ref would look like:
            `<start>..<end>`

            Where `<start>` is the start of the range (exclusive) and `<end>` is the end of the range
            (inclusive).

            Another way of specifying a version range is using the star-symbol: `*`

            Using `*` refers to "all available versions" in the space or branch and is only
            applicable in the cases in which a version range may be provided.

            <br>
            Samples:
              - `main:42` points to version 42 of the "main"-branch
              - `myTag` points to the version of the tag with ID "myTag"
              - `myBranch:37` Points to version 37 of the branch with ID "myBranch"
              - `42` points to version 42 of the "main"-branch
              - `myBranch:HEAD` points to the latest version of the branch with ID "myBranch"
              - `HEAD` points to the latest version of the "main"-branch
              - `myBranch` points to the latest version of the branch with ID "myBranch"
              - `myBranch:0..HEAD` points to all available versions of the branch with ID "myBranch"
              - `0..HEAD` also points to all available versions of the "main"-branch
              - `*` also points to all versions (short form)
              - `myBranch:*` also points to all versions of branch "myBranch" (short form)
              - `main:5..10` points to the versions in the interval `]5, 10]` of the "main"-branch
              - `5..10` also points to the versions in the interval `]5, 10]` of the "main"-branch

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Optional[FeatureCollectionModification]
            An array of features and their modifications response.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.write_features.post_features(
            space_id="spaceId",
        )
        """
        _response = self._raw_client.post_features(
            space_id,
            e=e,
            ne=ne,
            cr=cr,
            transactional=transactional,
            prefix_id=prefix_id,
            context=context,
            version_ref=version_ref,
            request_options=request_options,
        )
        return _response.data

    def put_features(
        self,
        space_id: str,
        *,
        version_ref: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Optional[FeatureCollectionModification]:
        """
        Create or replace the provided features.

        Parameters
        ----------
        space_id : str
            The unique identifier of the space.

        version_ref : typing.Optional[str]
            The query parameter used to specify the target version reference when reading or writing features.
            A reference describes a target tag or a branch and/or a version within that target branch.

            Default is: `main:HEAD`

            <br>
            Version references have the following syntax:

            <br>
            `[<branchName (optional, default: main)>:][<version (optional, default: HEAD)>] | [<tagName> (optional)]`

            <br>
            The "main"-branch is pointing to the space itself as it has been created in the first place.
            Defining the branch as part of the reference only becomes necessary if further
            branches have been created for the space, which should be addressed by the ref.

            <br>
            Depending on the use-case it can be necessary to specify a range of versions rather than
            only one version. In such a case the version part of the Ref would look like:
            `<start>..<end>`

            Where `<start>` is the start of the range (exclusive) and `<end>` is the end of the range
            (inclusive).

            Another way of specifying a version range is using the star-symbol: `*`

            Using `*` refers to "all available versions" in the space or branch and is only
            applicable in the cases in which a version range may be provided.

            <br>
            Samples:
              - `main:42` points to version 42 of the "main"-branch
              - `myTag` points to the version of the tag with ID "myTag"
              - `myBranch:37` Points to version 37 of the branch with ID "myBranch"
              - `42` points to version 42 of the "main"-branch
              - `myBranch:HEAD` points to the latest version of the branch with ID "myBranch"
              - `HEAD` points to the latest version of the "main"-branch
              - `myBranch` points to the latest version of the branch with ID "myBranch"
              - `myBranch:0..HEAD` points to all available versions of the branch with ID "myBranch"
              - `0..HEAD` also points to all available versions of the "main"-branch
              - `*` also points to all versions (short form)
              - `myBranch:*` also points to all versions of branch "myBranch" (short form)
              - `main:5..10` points to the versions in the interval `]5, 10]` of the "main"-branch
              - `5..10` also points to the versions in the interval `]5, 10]` of the "main"-branch

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Optional[FeatureCollectionModification]
            An array of features and their modifications response.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.write_features.put_features(
            space_id="spaceId",
        )
        """
        _response = self._raw_client.put_features(space_id, version_ref=version_ref, request_options=request_options)
        return _response.data

    def delete_features(
        self,
        space_id: str,
        *,
        id: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        context: typing.Optional[DeleteFeaturesRequestContext] = None,
        version_ref: typing.Optional[str] = None,
        erase_content: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Optional[FeatureCollectionModification]:
        """
        Delete the features with the provided ids.

        Parameters
        ----------
        space_id : str
            The unique identifier of the space.

        id : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma separated list of unique feature identifiers. These are the acceptable formats for this field:
              * id=value1,value2
              * id=value1&id=value2


            not required when eraseContent=true is used.

        context : typing.Optional[DeleteFeaturesRequestContext]
            The context where the operation will be performed on a composite space.
            If not specified, the operation occurs based on the extension rules.
            For additional information, see Space.extends.

            Available context are:
            |Context|Description|
            |-------|-----------|
            |default|The default value if none is given. For composite spaces the operation occurs based on the extension rules. For normal spaces this is the only valid context.|
            |extension|The operation will be executed only in the extension and no operation will be performed in the extended space.|
            |super|Only applicable for read-operations. The operation will be executed only in the space being extended (super space).|

        version_ref : typing.Optional[str]
            The query parameter used to specify the target version reference when reading or writing features.
            A reference describes a target tag or a branch and/or a version within that target branch.

            Default is: `main:HEAD`

            <br>
            Version references have the following syntax:

            <br>
            `[<branchName (optional, default: main)>:][<version (optional, default: HEAD)>] | [<tagName> (optional)]`

            <br>
            The "main"-branch is pointing to the space itself as it has been created in the first place.
            Defining the branch as part of the reference only becomes necessary if further
            branches have been created for the space, which should be addressed by the ref.

            <br>
            Depending on the use-case it can be necessary to specify a range of versions rather than
            only one version. In such a case the version part of the Ref would look like:
            `<start>..<end>`

            Where `<start>` is the start of the range (exclusive) and `<end>` is the end of the range
            (inclusive).

            Another way of specifying a version range is using the star-symbol: `*`

            Using `*` refers to "all available versions" in the space or branch and is only
            applicable in the cases in which a version range may be provided.

            <br>
            Samples:
              - `main:42` points to version 42 of the "main"-branch
              - `myTag` points to the version of the tag with ID "myTag"
              - `myBranch:37` Points to version 37 of the branch with ID "myBranch"
              - `42` points to version 42 of the "main"-branch
              - `myBranch:HEAD` points to the latest version of the branch with ID "myBranch"
              - `HEAD` points to the latest version of the "main"-branch
              - `myBranch` points to the latest version of the branch with ID "myBranch"
              - `myBranch:0..HEAD` points to all available versions of the branch with ID "myBranch"
              - `0..HEAD` also points to all available versions of the "main"-branch
              - `*` also points to all versions (short form)
              - `myBranch:*` also points to all versions of branch "myBranch" (short form)
              - `main:5..10` points to the versions in the interval `]5, 10]` of the "main"-branch
              - `5..10` also points to the versions in the interval `]5, 10]` of the "main"-branch

        erase_content : typing.Optional[bool]
            false - [default]

            true  - erase, wipe all content

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Optional[FeatureCollectionModification]
            An array of features and their modifications response.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.write_features.delete_features(
            space_id="spaceId",
        )
        """
        _response = self._raw_client.delete_features(
            space_id,
            id=id,
            context=context,
            version_ref=version_ref,
            erase_content=erase_content,
            request_options=request_options,
        )
        return _response.data

    def put_feature(
        self,
        space_id: str,
        feature_id: str,
        *,
        version_ref: typing.Optional[str] = None,
        id: typing.Optional[str] = OMIT,
        geometry: typing.Optional[Geometry] = OMIT,
        properties: typing.Optional[FeatureProperties] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Feature:
        """
        Creates or replaces a feature in the space.

        Parameters
        ----------
        space_id : str
            The unique identifier of the space.

        feature_id : str
            The unique identifier of a feature in the space.

        version_ref : typing.Optional[str]
            The query parameter used to specify the target version reference when reading or writing features.
            A reference describes a target tag or a branch and/or a version within that target branch.

            Default is: `main:HEAD`

            <br>
            Version references have the following syntax:

            <br>
            `[<branchName (optional, default: main)>:][<version (optional, default: HEAD)>] | [<tagName> (optional)]`

            <br>
            The "main"-branch is pointing to the space itself as it has been created in the first place.
            Defining the branch as part of the reference only becomes necessary if further
            branches have been created for the space, which should be addressed by the ref.

            <br>
            Depending on the use-case it can be necessary to specify a range of versions rather than
            only one version. In such a case the version part of the Ref would look like:
            `<start>..<end>`

            Where `<start>` is the start of the range (exclusive) and `<end>` is the end of the range
            (inclusive).

            Another way of specifying a version range is using the star-symbol: `*`

            Using `*` refers to "all available versions" in the space or branch and is only
            applicable in the cases in which a version range may be provided.

            <br>
            Samples:
              - `main:42` points to version 42 of the "main"-branch
              - `myTag` points to the version of the tag with ID "myTag"
              - `myBranch:37` Points to version 37 of the branch with ID "myBranch"
              - `42` points to version 42 of the "main"-branch
              - `myBranch:HEAD` points to the latest version of the branch with ID "myBranch"
              - `HEAD` points to the latest version of the "main"-branch
              - `myBranch` points to the latest version of the branch with ID "myBranch"
              - `myBranch:0..HEAD` points to all available versions of the branch with ID "myBranch"
              - `0..HEAD` also points to all available versions of the "main"-branch
              - `*` also points to all versions (short form)
              - `myBranch:*` also points to all versions of branch "myBranch" (short form)
              - `main:5..10` points to the versions in the interval `]5, 10]` of the "main"-branch
              - `5..10` also points to the versions in the interval `]5, 10]` of the "main"-branch

        id : typing.Optional[str]
            The unique identifier of the feature.

        geometry : typing.Optional[Geometry]

        properties : typing.Optional[FeatureProperties]
            The properties of the feature.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Feature
            A feature response.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.write_features.put_feature(
            space_id="spaceId",
            feature_id="featureId",
        )
        """
        _response = self._raw_client.put_feature(
            space_id,
            feature_id,
            version_ref=version_ref,
            id=id,
            geometry=geometry,
            properties=properties,
            request_options=request_options,
        )
        return _response.data

    def delete_feature(
        self,
        space_id: str,
        feature_id: str,
        *,
        context: typing.Optional[DeleteFeatureRequestContext] = None,
        version_ref: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Deletes an existing feature.

        Parameters
        ----------
        space_id : str
            The unique identifier of the space.

        feature_id : str
            The unique identifier of a feature in the space.

        context : typing.Optional[DeleteFeatureRequestContext]
            The context where the operation will be performed on a composite space.
            If not specified, the operation occurs based on the extension rules.
            For additional information, see Space.extends.

            Available context are:
            |Context|Description|
            |-------|-----------|
            |default|The default value if none is given. For composite spaces the operation occurs based on the extension rules. For normal spaces this is the only valid context.|
            |extension|The operation will be executed only in the extension and no operation will be performed in the extended space.|
            |super|Only applicable for read-operations. The operation will be executed only in the space being extended (super space).|

        version_ref : typing.Optional[str]
            The query parameter used to specify the target version reference when reading or writing features.
            A reference describes a target tag or a branch and/or a version within that target branch.

            Default is: `main:HEAD`

            <br>
            Version references have the following syntax:

            <br>
            `[<branchName (optional, default: main)>:][<version (optional, default: HEAD)>] | [<tagName> (optional)]`

            <br>
            The "main"-branch is pointing to the space itself as it has been created in the first place.
            Defining the branch as part of the reference only becomes necessary if further
            branches have been created for the space, which should be addressed by the ref.

            <br>
            Depending on the use-case it can be necessary to specify a range of versions rather than
            only one version. In such a case the version part of the Ref would look like:
            `<start>..<end>`

            Where `<start>` is the start of the range (exclusive) and `<end>` is the end of the range
            (inclusive).

            Another way of specifying a version range is using the star-symbol: `*`

            Using `*` refers to "all available versions" in the space or branch and is only
            applicable in the cases in which a version range may be provided.

            <br>
            Samples:
              - `main:42` points to version 42 of the "main"-branch
              - `myTag` points to the version of the tag with ID "myTag"
              - `myBranch:37` Points to version 37 of the branch with ID "myBranch"
              - `42` points to version 42 of the "main"-branch
              - `myBranch:HEAD` points to the latest version of the branch with ID "myBranch"
              - `HEAD` points to the latest version of the "main"-branch
              - `myBranch` points to the latest version of the branch with ID "myBranch"
              - `myBranch:0..HEAD` points to all available versions of the branch with ID "myBranch"
              - `0..HEAD` also points to all available versions of the "main"-branch
              - `*` also points to all versions (short form)
              - `myBranch:*` also points to all versions of branch "myBranch" (short form)
              - `main:5..10` points to the versions in the interval `]5, 10]` of the "main"-branch
              - `5..10` also points to the versions in the interval `]5, 10]` of the "main"-branch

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
        client.write_features.delete_feature(
            space_id="spaceId",
            feature_id="featureId",
        )
        """
        _response = self._raw_client.delete_feature(
            space_id, feature_id, context=context, version_ref=version_ref, request_options=request_options
        )
        return _response.data

    def patch_feature(
        self,
        space_id: str,
        feature_id: str,
        *,
        version_ref: typing.Optional[str] = None,
        id: typing.Optional[str] = OMIT,
        geometry: typing.Optional[Geometry] = OMIT,
        properties: typing.Optional[FeatureProperties] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Feature:
        """
        Patches an existing feature.

        Parameters
        ----------
        space_id : str
            The unique identifier of the space.

        feature_id : str
            The unique identifier of a feature in the space.

        version_ref : typing.Optional[str]
            The query parameter used to specify the target version reference when reading or writing features.
            A reference describes a target tag or a branch and/or a version within that target branch.

            Default is: `main:HEAD`

            <br>
            Version references have the following syntax:

            <br>
            `[<branchName (optional, default: main)>:][<version (optional, default: HEAD)>] | [<tagName> (optional)]`

            <br>
            The "main"-branch is pointing to the space itself as it has been created in the first place.
            Defining the branch as part of the reference only becomes necessary if further
            branches have been created for the space, which should be addressed by the ref.

            <br>
            Depending on the use-case it can be necessary to specify a range of versions rather than
            only one version. In such a case the version part of the Ref would look like:
            `<start>..<end>`

            Where `<start>` is the start of the range (exclusive) and `<end>` is the end of the range
            (inclusive).

            Another way of specifying a version range is using the star-symbol: `*`

            Using `*` refers to "all available versions" in the space or branch and is only
            applicable in the cases in which a version range may be provided.

            <br>
            Samples:
              - `main:42` points to version 42 of the "main"-branch
              - `myTag` points to the version of the tag with ID "myTag"
              - `myBranch:37` Points to version 37 of the branch with ID "myBranch"
              - `42` points to version 42 of the "main"-branch
              - `myBranch:HEAD` points to the latest version of the branch with ID "myBranch"
              - `HEAD` points to the latest version of the "main"-branch
              - `myBranch` points to the latest version of the branch with ID "myBranch"
              - `myBranch:0..HEAD` points to all available versions of the branch with ID "myBranch"
              - `0..HEAD` also points to all available versions of the "main"-branch
              - `*` also points to all versions (short form)
              - `myBranch:*` also points to all versions of branch "myBranch" (short form)
              - `main:5..10` points to the versions in the interval `]5, 10]` of the "main"-branch
              - `5..10` also points to the versions in the interval `]5, 10]` of the "main"-branch

        id : typing.Optional[str]
            The unique identifier of the feature.

        geometry : typing.Optional[Geometry]

        properties : typing.Optional[FeatureProperties]
            The properties of the feature.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Feature
            A feature response.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.write_features.patch_feature(
            space_id="spaceId",
            feature_id="featureId",
        )
        """
        _response = self._raw_client.patch_feature(
            space_id,
            feature_id,
            version_ref=version_ref,
            id=id,
            geometry=geometry,
            properties=properties,
            request_options=request_options,
        )
        return _response.data


class AsyncWriteFeaturesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawWriteFeaturesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawWriteFeaturesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawWriteFeaturesClient
        """
        return self._raw_client

    async def post_features(
        self,
        space_id: str,
        *,
        e: typing.Optional[PostFeaturesRequestE] = None,
        ne: typing.Optional[PostFeaturesRequestNe] = None,
        cr: typing.Optional[PostFeaturesRequestCr] = None,
        transactional: typing.Optional[bool] = None,
        prefix_id: typing.Optional[str] = None,
        context: typing.Optional[PostFeaturesRequestContext] = None,
        version_ref: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Optional[FeatureCollectionModification]:
        """
        This method allows to create, update and delete features. The behavior of the POST handler is controlled by three query parameters described in detail below. The name of the parameter reflects a condition to be matched. Its value reflects the corresponding action to be performed for this case.

        If no values are provided, the request is handled with the default values:

        ```

        ne=create&e=patch&transactional=true

        ```

        The three parameters and their possible values are:

        ### _ne_ - If Not Exists

        If no feature with the provided ID exists, or if the provided feature contains no ID, then one of the following actions can be used:

        * __create__  (default) - A new object is created.

        * __retain__ - No action is executed, allowing the execution of the batch operation to continue, even if the _transactional_ parameter is set to _true_.

        * __error__ - If no object with the provided ID exists, an error is raised, which would result in the whole batch operation to be aborted, if the _transactional_ parameter is set to _true_.

        ### _e_ - If Exists

        If an object with the provided ID exists, and _history_ is enabled for the space, there are 2 states which could be taken into account:

            1. The __ORIGIN__ state - the state that the client received and modified. The state is retrieved by using the value of the NS attribute _version_.

            2. The __HEAD__ state - the current state of the object in the space, including any changes applied to it in the meantime.


        The possible operations in detail:

        * __patch__  (default) - The feature object is handled as a _partial update object_. Therefore it could contain only the properties, which should be modified. Properties, which do not exist in the HEAD state of the object are inserted, the values for all existing properties are updated, unless the value of the property is set to _null_ , which will result in the property being removed from the object.

            If an _ORIGIN_ state is specified in the _partial update object_ and it is not the same as the _HEAD_ state, the patch is applied to the _HEAD_ state, but only in case that the differnce between _ORIGIN_ and _HEAD_ contains no conflicting changes( i.e. only different properties were modified ). Otherwise an error is raised, which will result in the batch operation being aborted, if the _transactional_ parameter is set to _true_.

        * __replace__ - If an object with the provided ID exists, it will be replaced with the provided feature object. If the _ORIGIN_ state is specified in the provided feature and differs from the _HEAD_ state, then a error is raised.

        * __merge__ - The provided feature object is handled as a full object version and not a partial update. If an _ORIGIN_ state is specified in the feature and it is not the same as the _HEAD_ state, the difference between the _ORIGIN_ state and provided version to the _HEAD_ state, but only in the case that the difference between _ORIGIN_ and _HEAD_ contains no conflicting changes. Otherwise an error is raised, which will result in the batch operation being aborted, if the _transactional_ parameter is set to _true_.

        * __delete__ - The feature with the provided is deleted.

        * __retain__ - The current state of the feature is retained and included in the response.

        * __error__ - Raises an error, if the object already exists.

        ### transactional - Transactional batch operation

        Defines, if modifying of the features, is executed as a single transactional batch operation (_true_:default) or as independent operations (_false_).
        There is a limit of 10 megs of data allowed for this operation.

        Parameters
        ----------
        space_id : str
            The unique identifier of the space.

        e : typing.Optional[PostFeaturesRequestE]
            The action to execute, when a feature with the provided ID exists. Default is _patch_.

        ne : typing.Optional[PostFeaturesRequestNe]
            The action to execute, when a feature with the provided ID does not exist or the feature contains no ID. Default is _create_.

        cr : typing.Optional[PostFeaturesRequestCr]
            The resolution strategy when a conflicting update of the same attribute occurs. To keep the value of the head state select _retain_. To overwrite the value of the head state select _replace_. To abort the entry update select _error_.

        transactional : typing.Optional[bool]
            Defines, if this is a transactional operation. Default is _true_.

        prefix_id : typing.Optional[str]
            If set all feature IDs are prefixed with the provided string.

        context : typing.Optional[PostFeaturesRequestContext]
            The context where the operation will be performed on a composite space.
            If not specified, the operation occurs based on the extension rules.
            For additional information, see Space.extends.

            Available context are:
            |Context|Description|
            |-------|-----------|
            |default|The default value if none is given. For composite spaces the operation occurs based on the extension rules. For normal spaces this is the only valid context.|
            |extension|The operation will be executed only in the extension and no operation will be performed in the extended space.|
            |super|Only applicable for read-operations. The operation will be executed only in the space being extended (super space).|

        version_ref : typing.Optional[str]
            The query parameter used to specify the target version reference when reading or writing features.
            A reference describes a target tag or a branch and/or a version within that target branch.

            Default is: `main:HEAD`

            <br>
            Version references have the following syntax:

            <br>
            `[<branchName (optional, default: main)>:][<version (optional, default: HEAD)>] | [<tagName> (optional)]`

            <br>
            The "main"-branch is pointing to the space itself as it has been created in the first place.
            Defining the branch as part of the reference only becomes necessary if further
            branches have been created for the space, which should be addressed by the ref.

            <br>
            Depending on the use-case it can be necessary to specify a range of versions rather than
            only one version. In such a case the version part of the Ref would look like:
            `<start>..<end>`

            Where `<start>` is the start of the range (exclusive) and `<end>` is the end of the range
            (inclusive).

            Another way of specifying a version range is using the star-symbol: `*`

            Using `*` refers to "all available versions" in the space or branch and is only
            applicable in the cases in which a version range may be provided.

            <br>
            Samples:
              - `main:42` points to version 42 of the "main"-branch
              - `myTag` points to the version of the tag with ID "myTag"
              - `myBranch:37` Points to version 37 of the branch with ID "myBranch"
              - `42` points to version 42 of the "main"-branch
              - `myBranch:HEAD` points to the latest version of the branch with ID "myBranch"
              - `HEAD` points to the latest version of the "main"-branch
              - `myBranch` points to the latest version of the branch with ID "myBranch"
              - `myBranch:0..HEAD` points to all available versions of the branch with ID "myBranch"
              - `0..HEAD` also points to all available versions of the "main"-branch
              - `*` also points to all versions (short form)
              - `myBranch:*` also points to all versions of branch "myBranch" (short form)
              - `main:5..10` points to the versions in the interval `]5, 10]` of the "main"-branch
              - `5..10` also points to the versions in the interval `]5, 10]` of the "main"-branch

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Optional[FeatureCollectionModification]
            An array of features and their modifications response.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.write_features.post_features(
                space_id="spaceId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.post_features(
            space_id,
            e=e,
            ne=ne,
            cr=cr,
            transactional=transactional,
            prefix_id=prefix_id,
            context=context,
            version_ref=version_ref,
            request_options=request_options,
        )
        return _response.data

    async def put_features(
        self,
        space_id: str,
        *,
        version_ref: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Optional[FeatureCollectionModification]:
        """
        Create or replace the provided features.

        Parameters
        ----------
        space_id : str
            The unique identifier of the space.

        version_ref : typing.Optional[str]
            The query parameter used to specify the target version reference when reading or writing features.
            A reference describes a target tag or a branch and/or a version within that target branch.

            Default is: `main:HEAD`

            <br>
            Version references have the following syntax:

            <br>
            `[<branchName (optional, default: main)>:][<version (optional, default: HEAD)>] | [<tagName> (optional)]`

            <br>
            The "main"-branch is pointing to the space itself as it has been created in the first place.
            Defining the branch as part of the reference only becomes necessary if further
            branches have been created for the space, which should be addressed by the ref.

            <br>
            Depending on the use-case it can be necessary to specify a range of versions rather than
            only one version. In such a case the version part of the Ref would look like:
            `<start>..<end>`

            Where `<start>` is the start of the range (exclusive) and `<end>` is the end of the range
            (inclusive).

            Another way of specifying a version range is using the star-symbol: `*`

            Using `*` refers to "all available versions" in the space or branch and is only
            applicable in the cases in which a version range may be provided.

            <br>
            Samples:
              - `main:42` points to version 42 of the "main"-branch
              - `myTag` points to the version of the tag with ID "myTag"
              - `myBranch:37` Points to version 37 of the branch with ID "myBranch"
              - `42` points to version 42 of the "main"-branch
              - `myBranch:HEAD` points to the latest version of the branch with ID "myBranch"
              - `HEAD` points to the latest version of the "main"-branch
              - `myBranch` points to the latest version of the branch with ID "myBranch"
              - `myBranch:0..HEAD` points to all available versions of the branch with ID "myBranch"
              - `0..HEAD` also points to all available versions of the "main"-branch
              - `*` also points to all versions (short form)
              - `myBranch:*` also points to all versions of branch "myBranch" (short form)
              - `main:5..10` points to the versions in the interval `]5, 10]` of the "main"-branch
              - `5..10` also points to the versions in the interval `]5, 10]` of the "main"-branch

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Optional[FeatureCollectionModification]
            An array of features and their modifications response.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.write_features.put_features(
                space_id="spaceId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.put_features(
            space_id, version_ref=version_ref, request_options=request_options
        )
        return _response.data

    async def delete_features(
        self,
        space_id: str,
        *,
        id: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        context: typing.Optional[DeleteFeaturesRequestContext] = None,
        version_ref: typing.Optional[str] = None,
        erase_content: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Optional[FeatureCollectionModification]:
        """
        Delete the features with the provided ids.

        Parameters
        ----------
        space_id : str
            The unique identifier of the space.

        id : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A comma separated list of unique feature identifiers. These are the acceptable formats for this field:
              * id=value1,value2
              * id=value1&id=value2


            not required when eraseContent=true is used.

        context : typing.Optional[DeleteFeaturesRequestContext]
            The context where the operation will be performed on a composite space.
            If not specified, the operation occurs based on the extension rules.
            For additional information, see Space.extends.

            Available context are:
            |Context|Description|
            |-------|-----------|
            |default|The default value if none is given. For composite spaces the operation occurs based on the extension rules. For normal spaces this is the only valid context.|
            |extension|The operation will be executed only in the extension and no operation will be performed in the extended space.|
            |super|Only applicable for read-operations. The operation will be executed only in the space being extended (super space).|

        version_ref : typing.Optional[str]
            The query parameter used to specify the target version reference when reading or writing features.
            A reference describes a target tag or a branch and/or a version within that target branch.

            Default is: `main:HEAD`

            <br>
            Version references have the following syntax:

            <br>
            `[<branchName (optional, default: main)>:][<version (optional, default: HEAD)>] | [<tagName> (optional)]`

            <br>
            The "main"-branch is pointing to the space itself as it has been created in the first place.
            Defining the branch as part of the reference only becomes necessary if further
            branches have been created for the space, which should be addressed by the ref.

            <br>
            Depending on the use-case it can be necessary to specify a range of versions rather than
            only one version. In such a case the version part of the Ref would look like:
            `<start>..<end>`

            Where `<start>` is the start of the range (exclusive) and `<end>` is the end of the range
            (inclusive).

            Another way of specifying a version range is using the star-symbol: `*`

            Using `*` refers to "all available versions" in the space or branch and is only
            applicable in the cases in which a version range may be provided.

            <br>
            Samples:
              - `main:42` points to version 42 of the "main"-branch
              - `myTag` points to the version of the tag with ID "myTag"
              - `myBranch:37` Points to version 37 of the branch with ID "myBranch"
              - `42` points to version 42 of the "main"-branch
              - `myBranch:HEAD` points to the latest version of the branch with ID "myBranch"
              - `HEAD` points to the latest version of the "main"-branch
              - `myBranch` points to the latest version of the branch with ID "myBranch"
              - `myBranch:0..HEAD` points to all available versions of the branch with ID "myBranch"
              - `0..HEAD` also points to all available versions of the "main"-branch
              - `*` also points to all versions (short form)
              - `myBranch:*` also points to all versions of branch "myBranch" (short form)
              - `main:5..10` points to the versions in the interval `]5, 10]` of the "main"-branch
              - `5..10` also points to the versions in the interval `]5, 10]` of the "main"-branch

        erase_content : typing.Optional[bool]
            false - [default]

            true  - erase, wipe all content

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Optional[FeatureCollectionModification]
            An array of features and their modifications response.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.write_features.delete_features(
                space_id="spaceId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_features(
            space_id,
            id=id,
            context=context,
            version_ref=version_ref,
            erase_content=erase_content,
            request_options=request_options,
        )
        return _response.data

    async def put_feature(
        self,
        space_id: str,
        feature_id: str,
        *,
        version_ref: typing.Optional[str] = None,
        id: typing.Optional[str] = OMIT,
        geometry: typing.Optional[Geometry] = OMIT,
        properties: typing.Optional[FeatureProperties] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Feature:
        """
        Creates or replaces a feature in the space.

        Parameters
        ----------
        space_id : str
            The unique identifier of the space.

        feature_id : str
            The unique identifier of a feature in the space.

        version_ref : typing.Optional[str]
            The query parameter used to specify the target version reference when reading or writing features.
            A reference describes a target tag or a branch and/or a version within that target branch.

            Default is: `main:HEAD`

            <br>
            Version references have the following syntax:

            <br>
            `[<branchName (optional, default: main)>:][<version (optional, default: HEAD)>] | [<tagName> (optional)]`

            <br>
            The "main"-branch is pointing to the space itself as it has been created in the first place.
            Defining the branch as part of the reference only becomes necessary if further
            branches have been created for the space, which should be addressed by the ref.

            <br>
            Depending on the use-case it can be necessary to specify a range of versions rather than
            only one version. In such a case the version part of the Ref would look like:
            `<start>..<end>`

            Where `<start>` is the start of the range (exclusive) and `<end>` is the end of the range
            (inclusive).

            Another way of specifying a version range is using the star-symbol: `*`

            Using `*` refers to "all available versions" in the space or branch and is only
            applicable in the cases in which a version range may be provided.

            <br>
            Samples:
              - `main:42` points to version 42 of the "main"-branch
              - `myTag` points to the version of the tag with ID "myTag"
              - `myBranch:37` Points to version 37 of the branch with ID "myBranch"
              - `42` points to version 42 of the "main"-branch
              - `myBranch:HEAD` points to the latest version of the branch with ID "myBranch"
              - `HEAD` points to the latest version of the "main"-branch
              - `myBranch` points to the latest version of the branch with ID "myBranch"
              - `myBranch:0..HEAD` points to all available versions of the branch with ID "myBranch"
              - `0..HEAD` also points to all available versions of the "main"-branch
              - `*` also points to all versions (short form)
              - `myBranch:*` also points to all versions of branch "myBranch" (short form)
              - `main:5..10` points to the versions in the interval `]5, 10]` of the "main"-branch
              - `5..10` also points to the versions in the interval `]5, 10]` of the "main"-branch

        id : typing.Optional[str]
            The unique identifier of the feature.

        geometry : typing.Optional[Geometry]

        properties : typing.Optional[FeatureProperties]
            The properties of the feature.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Feature
            A feature response.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.write_features.put_feature(
                space_id="spaceId",
                feature_id="featureId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.put_feature(
            space_id,
            feature_id,
            version_ref=version_ref,
            id=id,
            geometry=geometry,
            properties=properties,
            request_options=request_options,
        )
        return _response.data

    async def delete_feature(
        self,
        space_id: str,
        feature_id: str,
        *,
        context: typing.Optional[DeleteFeatureRequestContext] = None,
        version_ref: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Deletes an existing feature.

        Parameters
        ----------
        space_id : str
            The unique identifier of the space.

        feature_id : str
            The unique identifier of a feature in the space.

        context : typing.Optional[DeleteFeatureRequestContext]
            The context where the operation will be performed on a composite space.
            If not specified, the operation occurs based on the extension rules.
            For additional information, see Space.extends.

            Available context are:
            |Context|Description|
            |-------|-----------|
            |default|The default value if none is given. For composite spaces the operation occurs based on the extension rules. For normal spaces this is the only valid context.|
            |extension|The operation will be executed only in the extension and no operation will be performed in the extended space.|
            |super|Only applicable for read-operations. The operation will be executed only in the space being extended (super space).|

        version_ref : typing.Optional[str]
            The query parameter used to specify the target version reference when reading or writing features.
            A reference describes a target tag or a branch and/or a version within that target branch.

            Default is: `main:HEAD`

            <br>
            Version references have the following syntax:

            <br>
            `[<branchName (optional, default: main)>:][<version (optional, default: HEAD)>] | [<tagName> (optional)]`

            <br>
            The "main"-branch is pointing to the space itself as it has been created in the first place.
            Defining the branch as part of the reference only becomes necessary if further
            branches have been created for the space, which should be addressed by the ref.

            <br>
            Depending on the use-case it can be necessary to specify a range of versions rather than
            only one version. In such a case the version part of the Ref would look like:
            `<start>..<end>`

            Where `<start>` is the start of the range (exclusive) and `<end>` is the end of the range
            (inclusive).

            Another way of specifying a version range is using the star-symbol: `*`

            Using `*` refers to "all available versions" in the space or branch and is only
            applicable in the cases in which a version range may be provided.

            <br>
            Samples:
              - `main:42` points to version 42 of the "main"-branch
              - `myTag` points to the version of the tag with ID "myTag"
              - `myBranch:37` Points to version 37 of the branch with ID "myBranch"
              - `42` points to version 42 of the "main"-branch
              - `myBranch:HEAD` points to the latest version of the branch with ID "myBranch"
              - `HEAD` points to the latest version of the "main"-branch
              - `myBranch` points to the latest version of the branch with ID "myBranch"
              - `myBranch:0..HEAD` points to all available versions of the branch with ID "myBranch"
              - `0..HEAD` also points to all available versions of the "main"-branch
              - `*` also points to all versions (short form)
              - `myBranch:*` also points to all versions of branch "myBranch" (short form)
              - `main:5..10` points to the versions in the interval `]5, 10]` of the "main"-branch
              - `5..10` also points to the versions in the interval `]5, 10]` of the "main"-branch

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
            await client.write_features.delete_feature(
                space_id="spaceId",
                feature_id="featureId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_feature(
            space_id, feature_id, context=context, version_ref=version_ref, request_options=request_options
        )
        return _response.data

    async def patch_feature(
        self,
        space_id: str,
        feature_id: str,
        *,
        version_ref: typing.Optional[str] = None,
        id: typing.Optional[str] = OMIT,
        geometry: typing.Optional[Geometry] = OMIT,
        properties: typing.Optional[FeatureProperties] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Feature:
        """
        Patches an existing feature.

        Parameters
        ----------
        space_id : str
            The unique identifier of the space.

        feature_id : str
            The unique identifier of a feature in the space.

        version_ref : typing.Optional[str]
            The query parameter used to specify the target version reference when reading or writing features.
            A reference describes a target tag or a branch and/or a version within that target branch.

            Default is: `main:HEAD`

            <br>
            Version references have the following syntax:

            <br>
            `[<branchName (optional, default: main)>:][<version (optional, default: HEAD)>] | [<tagName> (optional)]`

            <br>
            The "main"-branch is pointing to the space itself as it has been created in the first place.
            Defining the branch as part of the reference only becomes necessary if further
            branches have been created for the space, which should be addressed by the ref.

            <br>
            Depending on the use-case it can be necessary to specify a range of versions rather than
            only one version. In such a case the version part of the Ref would look like:
            `<start>..<end>`

            Where `<start>` is the start of the range (exclusive) and `<end>` is the end of the range
            (inclusive).

            Another way of specifying a version range is using the star-symbol: `*`

            Using `*` refers to "all available versions" in the space or branch and is only
            applicable in the cases in which a version range may be provided.

            <br>
            Samples:
              - `main:42` points to version 42 of the "main"-branch
              - `myTag` points to the version of the tag with ID "myTag"
              - `myBranch:37` Points to version 37 of the branch with ID "myBranch"
              - `42` points to version 42 of the "main"-branch
              - `myBranch:HEAD` points to the latest version of the branch with ID "myBranch"
              - `HEAD` points to the latest version of the "main"-branch
              - `myBranch` points to the latest version of the branch with ID "myBranch"
              - `myBranch:0..HEAD` points to all available versions of the branch with ID "myBranch"
              - `0..HEAD` also points to all available versions of the "main"-branch
              - `*` also points to all versions (short form)
              - `myBranch:*` also points to all versions of branch "myBranch" (short form)
              - `main:5..10` points to the versions in the interval `]5, 10]` of the "main"-branch
              - `5..10` also points to the versions in the interval `]5, 10]` of the "main"-branch

        id : typing.Optional[str]
            The unique identifier of the feature.

        geometry : typing.Optional[Geometry]

        properties : typing.Optional[FeatureProperties]
            The properties of the feature.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Feature
            A feature response.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.write_features.patch_feature(
                space_id="spaceId",
                feature_id="featureId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.patch_feature(
            space_id,
            feature_id,
            version_ref=version_ref,
            id=id,
            geometry=geometry,
            properties=properties,
            request_options=request_options,
        )
        return _response.data
