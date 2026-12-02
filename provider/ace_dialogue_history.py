from dify_plugin import ToolProvider
from dify_plugin.errors.tool import ToolProviderCredentialValidationError

from tools.client import DialogueHistory


class DialogueHistoryProvider(ToolProvider):
    def _validate_credentials(self, credentials: dict) -> None:
        try:
            DialogueHistory(credentials.get("acedata_bearer_token")).list(
                offset=0, limit=1
            )
        except RuntimeError as error:
            raise ToolProviderCredentialValidationError(str(error)) from None
