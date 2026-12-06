# Ace AI Dialogue History for Dify

> **Retired standalone Dify plugin.** Standalone Dify development and new submissions have ended. Existing installations can continue using the original plugin. The last author package is [v0.1.1](https://github.com/AceDataCloud/AIChatDify/releases/tag/v0.1.1) and remains available for workspaces that allow local installation. Saved dialogue history reads existing conversations. New workflows can use the documented conversation API and must apply the same access boundaries and pagination.

Dify Workflows can find saved Ace AI Dialogue conversations and reuse visible text from an existing conversation. Use this plugin for handoffs, follow-up reports, or connecting a saved conversation to another workflow step. It uses the [AI Dialogue v2 API](https://platform.acedata.cloud/documents/aichat2-conversations).

## Setup

1. Install the plugin in your Dify workspace. The package supports Dify 1.17.1 and later.
2. Open the plugin credentials page and add an [Ace Data Cloud application key](https://platform.acedata.cloud/console/applications) that is authorized for the conversations you intend to use. On the **General Application** card, if no key is shown, select **Create API Key**, then copy the key shown. For a separate key, use **Manage Keys → Create**. Paste the key without an authorization header or Bearer prefix.
3. Add **List Saved Conversations** to find conversation IDs, or add **Read Saved Conversation** when a prior step already supplies an ID. Sample Workflow files are in the [source repository](https://github.com/AceDataCloud/AIChatDify/tree/main/examples).

## Tools

| Tool | Inputs | Workflow outputs |
| --- | --- | --- |
| List Saved Conversations | Offset 0–10,000 and page size 1–20 | Conversation ID, title, model, model family and update time for each summary, plus the total |
| Read Saved Conversation | A single saved conversation ID | Conversation metadata, up to 20 visible user and assistant text messages, and a truncation flag |

Each operation reads saved state with one request. The transcript returns the most recent visible text and caps each message at 4,000 characters, preserving chronological order. Credential validation queries one summary page and discards the result. Read operations use the Ace identity carried by the configured key. Reserve credentials for authorized workflow users and use private workspaces for sensitive transcripts.

The tool connects only to the documented Ace Data Cloud HTTPS API. See [Privacy](PRIVACY.md) for what data is sent and what Dify may retain. Source and issues are available on [GitHub](https://github.com/AceDataCloud/AIChatDify).
