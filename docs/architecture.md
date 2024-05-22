# architecture

```
producer -> queue -> worker pool -> handler -> (optional) sink
                                       |
                                       v
                                     retry / dlq
```

queue is pluggable - in-memory by default. redis option for multi-process.

workers:
- pull tasks from queue
- run handler
- on exception: backoff + requeue, or send to dlq after max retries

metrics tracks per-task timings and ok/fail counters.
