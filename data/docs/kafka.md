# Apache Kafka

Kafka is a distributed log. Producers append records to topics, and each topic is split into partitions so that writes and reads can scale across brokers. Records are kept for a configured retention period, whether or not anyone has read them.

Every consumer group tracks its own offset in each partition. Because the data stays on disk, a new service can start from the beginning and replay the full history, and many independent services can read the same events without stepping on each other.

Ordering is guaranteed only inside a partition, so the partition key matters. Pick a key such as an account id when all events for one account must be processed in order.

Kafka suits event sourcing, change data capture, stream processing and building audit trails, where replay and fan-out to many readers are the point.
