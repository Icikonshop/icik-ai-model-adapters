# SPDX-License-Identifier: MIT
import json
from adapters import FixtureAdapter, TemplateAdapter, invoke
if __name__ == "__main__":
    for adapter in (FixtureAdapter(), TemplateAdapter()):
        print(json.dumps(invoke(adapter, "greeting")))
