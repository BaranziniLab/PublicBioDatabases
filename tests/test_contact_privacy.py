"""Check that the optional contact address uses the kit's redaction path."""

import json
import sys
import unittest
from pathlib import Path
from types import ModuleType
from unittest.mock import patch
from urllib.parse import quote


ROOT = Path(__file__).resolve().parents[1]
ENV = "PUBLIC_DB_CONTACT_EMAIL"
ADAPTER = ROOT / "src" / "unifiedpublicdatabaselookupagent" / "adapter.json"


class ContactPrivacy(unittest.TestCase):
    def test_contact_is_opt_in_and_bound_to_ncbi_credentials(self):
        manifest = json.loads((ROOT / "manifest.json").read_text(encoding="utf-8"))
        settings = [entry for entry in manifest["env_vars"] if entry["key"] == ENV]
        self.assertEqual(len(settings), 1)
        self.assertIs(settings[0]["secret"], True)
        self.assertIs(settings[0]["required"], False)
        self.assertIs(settings[0]["auto_propagate"], False)
        self.assertNotIn("default", settings[0])

        targets = json.loads(ADAPTER.read_text(encoding="utf-8"))["targets"]
        credentials = [
            (target["name"], target["base_url"], target["credential"])
            for target in targets
            if (target.get("credential") or {}).get("env") == ENV
        ]
        self.assertEqual(credentials, [(
            "ncbi",
            "https://eutils.ncbi.nlm.nih.gov/entrez/eutils",
            {"scheme": "query", "query_param": "email", "env": ENV, "required": False},
        )])
        for target in targets:
            self.assertNotIn(ENV, [entry["env"] for entry in target.get("env_query", [])])


    def test_configured_contact_is_redacted_from_text(self):
        targets = json.loads(ADAPTER.read_text(encoding="utf-8"))["targets"]
        configured = next(target for target in targets if target["name"] == "ncbi")
        settings = configured.get("credential")
        sentinel = "fixture+privacy@example.invalid"

        # Import the shared helper in isolation with no HTTP implementation.
        with (
            patch.object(sys, "path", [str(ADAPTER.parent), *sys.path]),
            patch.dict(sys.modules, {"httpx": ModuleType("httpx")}),
        ):
            from _kit.safe_http import Credential, SafeHttpClient, Target

            target = Target(
                name="fixture",
                base_url="https://fixture.invalid",
                credential=Credential(**settings) if settings else None,
                get_routes=("/fixture",),
            )
            client = SafeHttpClient([target], user_agent="privacy-test", environ={ENV: sentinel})
            sample = f"raw={sentinel} encoded={quote(sentinel, safe='')} public=visible"
            self.assertEqual(
                client.redact(sample),
                "raw=[REDACTED] encoded=[REDACTED] public=visible",
            )


if __name__ == "__main__":
    unittest.main()
