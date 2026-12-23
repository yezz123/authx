import sys
from inspect import iscoroutinefunction

if sys.version_info >= (3, 10):  # pragma: no cover
    from typing import ParamSpecKwargs
else:
    from typing_extensions import ParamSpecKwargs  # pragma: no cover

from typing import Generic, Optional, cast

from authx.types import ModelCallback, T, TokenCallback


class _CallbackHandler(Generic[T]):
    """Base class for callback handlers in AuthX.

    Args:
        Generic (T): Model type

    Raises:
        AttributeError: If callback is not set
    """

    def __init__(self, model: Optional[T] = None) -> None:
        """Base class for callback handlers in AuthX.

        Args:
            model (T): Model instance
        """
        self._model: Optional[T] = model
        self.callback_get_model_instance: Optional[ModelCallback[T]] = None
        self.callback_is_token_in_blocklist: Optional[TokenCallback] = None

        # Exceptions
        self._callback_model_set_exception = AttributeError(
            f"Model callback not set for {self._model.__class__.__name__} instance"
        )
        self._callback_token_set_exception = AttributeError(
            f"Token callback not set for {self._model.__class__.__name__} instance"
        )

    @property
    def is_model_callback_set(self) -> bool:
        """Check if callback is set for model instance."""
        return self.callback_get_model_instance is not None

    @property
    def is_token_callback_set(self) -> bool:
        """Check if callback is set for token."""
        return self.callback_is_token_in_blocklist is not None

    def _check_model_callback_is_set(self, ignore_errors: bool = False) -> bool:
        """Check if callback is set for model instance and raise exception if not set."""
        if self.is_model_callback_set:
            return True
        if not ignore_errors:
            raise self._callback_model_set_exception
        return False

    def _check_token_callback_is_set(self, ignore_errors: bool = False) -> bool:
        """Check if callback is set for token and raise exception if not set."""
        if self.is_token_callback_set:
            return True
        if not ignore_errors:
            raise self._callback_token_set_exception
        return False

    def set_callback_get_model_instance(self, callback: ModelCallback[T]) -> None:
        """Set callback for model instance."""
        self.callback_get_model_instance = callback

    def set_callback_token_blocklist(self, callback: TokenCallback) -> None:
        """Set callback for token."""
        self.callback_is_token_in_blocklist = callback

    def set_subject_getter(self, callback: ModelCallback[T]) -> None:
        """Set the callback to run for subject retrieval and serialization."""
        self.set_callback_get_model_instance(callback)

    def set_token_blocklist(self, callback: TokenCallback) -> None:
        """Set the callback to run for validation of revoked tokens."""
        self.set_callback_token_blocklist(callback)

    async def _get_current_subject(self, uid: str, **kwargs: ParamSpecKwargs) -> Optional[T]:
        """Get current model instance from callback."""
        self._check_model_callback_is_set()
        callback: Optional[ModelCallback[T]] = self.callback_get_model_instance
        if callback is None:
            return None
        if iscoroutinefunction(callback):
            return await callback(uid, **kwargs)
        return cast(Optional[T], callback(uid, **kwargs))

    async def is_token_in_blocklist(self, token: Optional[str], **kwargs: ParamSpecKwargs) -> bool:
        """Check if token is in blocklist.

        A token with an ECDSA signature (ES256, ES256K, ES384, ES512) has two valid texts,
        so the callback is asked about the second one too.
        """
        callback: Optional[TokenCallback] = self.callback_is_token_in_blocklist
        if callback is None or token is None:
            return False
        if await self._ask_blocklist(callback, token, **kwargs):
            return True
        twin = self._get_twin_token(token)
        return twin is not None and await self._ask_blocklist(callback, twin, **kwargs)

    def _get_twin_token(self, token: str) -> Optional[str]:
        """Return the other valid text of a token, which depends on the algorithm of the instance."""
        return None

    @staticmethod
    async def _ask_blocklist(callback: TokenCallback, token: str, **kwargs: ParamSpecKwargs) -> bool:
        if iscoroutinefunction(callback):
            return cast(bool, await callback(token, **kwargs))
        return cast(bool, callback(token, **kwargs))
