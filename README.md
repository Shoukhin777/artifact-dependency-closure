# Artifact Dependency Closure

Created and owned by Shoukhin.

Audit the declared dependency closure of a release artifact, identifying missing dependencies, reachable cycles and unused inventory entries.

## Usage

Python 3.10+; standard library only. Save this synthetic input as input.json:

```json
{
  "roots": [
    "app"
  ],
  "components": [
    {
      "id": "app",
      "depends": [
        "core"
      ]
    },
    {
      "id": "core",
      "depends": [
        "util"
      ]
    },
    {
      "id": "util",
      "depends": []
    },
    {
      "id": "unused",
      "depends": []
    }
  ]
}
```

```sh
python tool.py input.json
python -m unittest -v
```

Exit 0 means the modeled gate passed, 1 means findings or insufficient evidence, and 2 means invalid input.

## AI and automation integration

| Field | Details |
| --- | --- |
| Interface | CLI |
| Runtime | Python 3.10+ |
| Input | An explicit graph of named artifact components and dependencies, plus a nonempty list of release root IDs. |
| Output | Reachable components, missing dependency edges, cycle-blocked nodes, unused inventory entries and a closure gate. |
| Limitations | Names represent exact caller-normalized component identities; no package installation, version resolution, vulnerability discovery or proof of supply-chain integrity. Cycle-blocked includes nodes depending on a cycle, not necessarily only cycle members. Only the selected roots are audited. |

Use synthetic or authorized inputs; review source and examples before integration. No execution permission or external search ranking is implied.

Machine-readable discovery: [project-metadata.json](project-metadata.json), [llms.txt](llms.txt).

## Search topics

#Dependencies #ReleaseEngineering #SupplyChain #GraphAlgorithms #SoftwareInventory #Python #UnlimitedbdLabs #Automation #OpenSource #OfflineTools

## License
MIT. See LICENSE.
