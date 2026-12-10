# Four short ER examples (Module 2 Task B)

## 1. Machine and nameplate (1:1)

```mermaid
erDiagram
    MACHINE ||--|| NAMEPLATE : has
    MACHINE { int machine_id PK }
    NAMEPLATE { int machine_id PK,FK
                string serial_no
                string manufacturer }
```

The diagram shows the business rule of exactly one nameplate per machine. Using the machine key as the nameplate’s primary and foreign key enforces at most one. Requiring every machine to have one also needs a controlled creation transaction, or the nameplate fields can live as required attributes of the machine.

## 2. Machine and sensors (1:n)

```mermaid
erDiagram
    MACHINE ||--o{ SENSOR : carries
    MACHINE { int machine_id PK }
    SENSOR { int sensor_id PK
             int machine_id FK }
```

Foreign key belongs on the *many* side: SENSOR.

## 3. Work orders and parts (m:n)

```mermaid
erDiagram
    WORK_ORDER ||--o{ ORDER_PART : includes
    PART ||--o{ ORDER_PART : included_in
    WORK_ORDER { int order_id PK }
    PART { string part_no PK }
    ORDER_PART { int order_id PK,FK
                 string part_no PK,FK }
```

A junction table `ORDER_PART` has the composite PK `(order_id, part_no)`, preventing a repeated part in the same order.

## 4. Jobs, technicians and machines

```mermaid
erDiagram
    TECHNICIAN ||--o{ MAINT_JOB : performs
    MACHINE ||--o{ MAINT_JOB : receives
    TECHNICIAN { int technician_id PK }
    MACHINE { int machine_id PK }
    MAINT_JOB { int job_id PK
                int machine_id FK
                int technician_id FK
                date done_on }
```

A job is an **entity** because it has its own `job_id`, date, and potentially multiple parts. The technician is an entity; the name is an attribute.

## SQL proof for example 2

```sql
PRAGMA foreign_keys=ON;
CREATE TABLE example_machine(machine_id INTEGER PRIMARY KEY);
CREATE TABLE example_sensor(sensor_id INTEGER PRIMARY KEY,
    machine_id INTEGER NOT NULL REFERENCES example_machine(machine_id));
INSERT INTO example_machine VALUES (1);
INSERT INTO example_sensor VALUES (100, 1), (101, 1);
SELECT machine_id, COUNT(*) AS sensors FROM example_sensor GROUP BY machine_id;
-- Expected: 1 | 2
```
