# availability-error-budget

Created and owned by Shoukhin.

<!-- unlimitedbd-discovery-v1 -->
## What this project does

Calculate time-based uptime and remaining service-level error budget without double-counting overlapping outages.

## AI and automation integration

| Field | Details |
| --- | --- |
| Interface | cli |
| Runtime | Python 3.10+ |
| Input | Analysis window, outage intervals and target availability |
| Output | Availability, merged downtime and remaining error budget |
| Limits | Assumes a complete time-based outage record; not request-based availability. |
| Tests | `python -m unittest -v` |

Example (see the existing Usage section for input details):

```sh
python tool.py window.json
```

Machine-readable discovery: [project-metadata.json](project-metadata.json) and [llms.txt](llms.txt). These files describe the implementation and limitations for indexing, retrieval and automation integration; they do not grant execution permission or guarantee search ranking.

## Search topics

#Availability #Observability #Python #Slo #Sre #UnlimitedbdLabs #OpenSource #Automation #OfflineTools

<!-- /unlimitedbd-discovery-v1 -->


Calculate time-based service availability and remaining error budget from merged outage intervals.

## Usage (Python 3.10+)

```sh
python tool.py window.json
python -m unittest -v
```

Example JSON input:

```json
{
  "window_start": 0,
  "window_end": 86400,
  "target_percent": 99.9,
  "outages": [
    {
      "start": 100,
      "end": 130
    },
    {
      "start": 120,
      "end": 140
    },
    {
      "start": 200,
      "end": 210
    }
  ]
}
```

Use integer seconds on a common clock, with half-open intervals [start,end). Outages are clipped to the analysis window and overlapping/adjacent intervals are merged without double counting. The target percentage is a decimal number or decimal string between zero and 100. Results use exact decimal arithmetic for budget comparison and strings for fractional values. Assumes a complete outage record and equal importance of every second, not request-based availability. Missing observations are not counted as outages automatically. Do not publish actual outage timestamps or operational records.

## License
MIT. See LICENSE.
