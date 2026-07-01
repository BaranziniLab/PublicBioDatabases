# UnifiedPublicDatabaseLookupAgent

MCP router for provenance-first public database lookups across biomedical, chemistry, materials, literature, regulatory, patent, and scientific data APIs.

This BioRouter extension is distributed as a BRXT bundle and licensed under Apache-2.0. Use it as a conservative router for identifier lookup, public metadata retrieval, and provenance capture across heterogeneous scientific databases.

## Tools

- `get_unifiedpublicdatabaselookupagent_status`
- `list_unifiedpublicdatabaselookupagent_api_targets`
- `call_unifiedpublicdatabaselookupagent_api`
- `plan_unifiedpublicdatabaselookupagent_command`
- `run_unifiedpublicdatabaselookupagent_command`
- `summarize_unifiedpublicdatabaselookupagent_resource`

HTTP mutation methods are blocked unless the caller supplies `allow_mutation=true` after explicit user approval. Local command execution is disabled by default because the allowlist is empty; if commands are added later, `run_unifiedpublicdatabaselookupagent_command` still requires `allow_execute=true`.

## Install

```bash
biorouter extension install unifiedpublicdatabaselookupagent.brxt
```

## License

Apache-2.0.
