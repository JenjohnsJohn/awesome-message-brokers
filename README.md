# Awesome Message brokers

Separate delivery attempts from committed work.

## Decision

A publisher confirm concerns the broker receiving the message. A consumer acknowledgement follows handling. Simulate a crash after a successful write and before acknowledgement. Use a durable event ID in the same transaction as the write to suppress duplicate effects on redelivery. Compare with replaying a Kafka partition from an earlier offset.

## Reading path

1. [Review acknowledgement scopes](https://www.rabbitmq.com/docs/confirms)
2. [Inspect consumer lifecycle](https://www.rabbitmq.com/docs/consumers)
3. [Compare log consumption](https://kafka.apache.org/documentation/)

## Reproduce the example

Run `python3 example.py` with Python 3.11 or later. Each assertion below runs offline. A successful run prints `All examples passed`.

```python
def committed(deliveries):
    done = set()
    for key, success in deliveries:
        if success:
            done.add(key)
    return sorted(done)

assert committed([("a", False), ("a", True)]) == ["a"]
assert committed([("a", True)] * 3) == ["a"]
assert committed([("a", False)]) == []
```

## Limitations

Single consumer simulation. No live broker, persistence or atomic transaction. CI checks the Python reference behavior only. External pages and framework integrations require separate verification.

[Contribute](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT](LICENSE)
