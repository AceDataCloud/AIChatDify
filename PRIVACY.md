# Privacy

Workspace owners configure an Ace Data Cloud application key through Dify's secret credential field. The key is sent to the fixed destination https://api.acedata.cloud/aichat2/conversations in the Authorization header. Each request also sends pagination controls or the one conversation ID requested by the workflow.

Ace Data Cloud returns saved history visible to the authenticated Ace identity. The list output contains selected summary metadata. The transcript output includes user and assistant text, which may contain personal or sensitive content supplied in the original conversation. Dify can retain tool outputs in execution history under the workspace's retention settings. Downstream workflow steps can access the outputs. Workspace administrators control credentials and access to those workflows.

The plugin processes each response in memory and filters out system messages, tool payloads, attachments, ownership fields and public sharing tokens. It keeps no independent persistent store or telemetry, and emits fixed error messages without response bodies or credentials. Credential validation reads one summary page and discards it. See the [Ace Data Cloud privacy policy](https://acedata.cloud/privacy) for service-side handling.
