# RabbitMQ

RabbitMQ is a message broker built around queues. A producer publishes a message to an exchange, routing rules decide which queues receive it, and a consumer takes the message off a queue and acknowledges it once the work is done.

After acknowledgement the message is gone. That makes RabbitMQ a natural fit for background jobs and task distribution, where each unit of work should be done exactly once by one worker.

Exchanges come in a few flavours: direct, topic, fanout and headers. Dead-letter queues catch messages that fail repeatedly, and per-message time-to-live lets stale work expire on its own.

When you need request and reply, priority queues or fine-grained routing per message, RabbitMQ is usually simpler to run than a log-based system.
