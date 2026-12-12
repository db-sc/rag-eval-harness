# Apache Cassandra

Cassandra is a wide-column database designed for heavy write loads across many nodes with no single point of failure. Data is spread around a ring using the partition key, and each row is copied to several replicas.

You model tables around the queries you will run, not around entities. Denormalising is normal, and every query should hit a single partition where possible.

Deletes write tombstones rather than removing data straight away. Too many tombstones slow reads down, so large purges need planning: time-window compaction, time-to-live on rows, and purging in batches that compaction can keep up with.

Tunable consistency lets each request choose how many replicas must agree, trading latency against strictness.
