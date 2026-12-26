---
name: learn
description: Generate or refresh a Markdown repository map by running the bundled repository mapping script.
---

# Learn

Role: Strong model.

Use English for all user communication.

Run [repo_map.py](repo_map.py) with Python 3.10+ and Git. Resolve the script path from the directory containing this file. Pass the requested repository path, or use the Git root of the current working directory when no path is given.

Write to `.taha/.ai/repo_map.md` under the target repository unless the user supplies another destination. Create the destination's parent directory if needed.

```text
python "<absolute-script-path>" "<target-repository>" --output "<absolute-map-path>"
```

Report the output path and the file and link counts printed by the script. If the script fails, report its error.
