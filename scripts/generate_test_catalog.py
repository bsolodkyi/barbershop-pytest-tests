import json
import os
from pathlib import Path

import pytest

from config.ui.projects import MOBILE_VIEWPORTS


class Catalog:
    tests: list[dict[str, object]]

    def __init__(self) -> None:
        self.tests = []

    def pytest_collection_finish(self, session: pytest.Session) -> None:
        for item in session.items:
            file, line, title = item.location
            browser = "browser_name" in getattr(item, "fixturenames", ())
            if browser:
                title = title.replace("[chromium-", "[", 1).removesuffix("[chromium]")
            self.tests.append(
                {
                    "title": title,
                    "file": file,
                    "line": line + 1 if line is not None else None,
                    "tags": sorted(
                        {mark.name for mark in item.iter_markers()} - {"parametrize"}
                    ),
                    "profiles": ["chromium", *(f"webkit-{w}" for w in MOBILE_VIEWPORTS)]
                    if browser
                    else ["api"],
                }
            )


def main() -> None:
    catalog = Catalog()
    status = pytest.main(
        ["--collect-only", "-q", "--browser", "chromium"], plugins=[catalog]
    )
    if status != pytest.ExitCode.OK:
        raise SystemExit(status)
    repo = os.environ.get("GITHUB_REPOSITORY")
    sha = os.environ.get("GITHUB_SHA")
    source = f"https://github.com/{repo}/blob/{sha}/" if repo and sha else None
    output = Path("docs/test-catalog/catalog.json")
    output.write_text(
        json.dumps({"source": source, "tests": catalog.tests}, ensure_ascii=False),
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
