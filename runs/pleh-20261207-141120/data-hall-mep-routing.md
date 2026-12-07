# pleh-20261207-141120 / data-hall-mep-routing

## Outcome

- score: 0.0  reward: 0.0
- status: ok (kind ok)
- grader exec_status: ERR_NO_SUBMISSION
- minutes: 11.2  cost: $0.00
- tokens: {}
- symptoms: model_broken, model_error_loop

## Grader

verifier/metrics.json:

```text
{
  "combined_score": 0.0,
  "valid": 0.0,
  "exec_status": "ERR_NO_SUBMISSION",
  "reason": "submission stub was never replaced"
}
```

verifier/test-stdout.txt (last 0 of 0 bytes):

```text
(empty)
```

## Timeline

```text
harness: model deepseek-v4.1-flash, effort max, cap 2.0
harness: phase orient: spent $0.000 of $2.00; tokens in 0 (cached 0), out 0; 0 s elapsed
harness: model call failed (could not connect to 172.17.0.1:11435); again in 5 s
harness: model call failed (could not connect to 172.17.0.1:11435); again in 15 s
harness: SYMPTOM model_error_loop [orient]: could not connect to 172.17.0.1:11435
harness: model call failed (could not connect to 172.17.0.1:11435); again in 30 s
harness: model call failed (could not connect to 172.17.0.1:11435); again in 60 s
harness: model call failed (could not connect to 172.17.0.1:11435); again in 120 s
harness: model call failed (could not connect to 172.17.0.1:11435); again in 300 s
harness: model call failed for good: could not connect to 172.17.0.1:11435
harness: SYMPTOM model_broken [orient]: could not connect to 172.17.0.1:11435
harness: stopped early on symptom model_broken; symptoms: model_error_loop, model_broken
```

## Last verifier report

(not logged)

## Notes at the end

Whole file: data-hall-mep-routing.notes.md

```text
(empty)
```

## Deliverables

| path | bytes | at the end |
|---|---|---|
| app/files/dc_model__hall_seed000_d000__mep_routing/output/solution.py |  | MISSING |

Harness listing before the report:

```text
cat: /tmp/harness/deliverables.txt: No such file or directory

--- sizes (missing = not on disk)
/usr/bin/bash: line 1: /tmp/harness/deliverables.txt: No such file or directory
--- scratch

done after 4 request(s)
serve status=completed
serve stop condition: done
{"type": "result", "result": "Stopped early by the harness (dev mode) on symptom model_broken."}
```

## Final message head

```text
Stopped early by the harness (dev mode) on symptom model_broken.
```

## Sources

- /home/minh/dev/ple/runs/pleh-20261207-141120/attempt1/jobs/dev/data-hall-mep-routing__iXWoTWh/agent/my-ple-harness.txt
- /home/minh/dev/ple/runs/pleh-20261207-141120/attempt1/jobs/dev/data-hall-mep-routing__iXWoTWh/agent/trajectory.json
- /home/minh/dev/ple/runs/pleh-20261207-141120/attempt1/jobs/dev/data-hall-mep-routing__iXWoTWh/verifier/metrics.json
- /home/minh/dev/ple/runs/pleh-20261207-141120/attempt1/jobs/dev/data-hall-mep-routing__iXWoTWh/verifier/test-stdout.txt
- /home/minh/dev/ple/runs/pleh-20261207-141120/attempt1/jobs/dev/data-hall-mep-routing__iXWoTWh/deliverables/final_message.md
- /home/minh/dev/ple/runs/pleh-20261207-141120/attempt1/jobs/dev/data-hall-mep-routing__iXWoTWh/deliverables/capture.json
- /home/minh/dev/ple/runs/pleh-20261207-141120/attempt1/jobs/dev/data-hall-mep-routing__iXWoTWh/result.json
