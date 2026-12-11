# availability-error-budget

Created and owned by Shoukhin.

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
