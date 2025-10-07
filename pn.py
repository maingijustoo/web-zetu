from graphviz import Digraph

# Create Digraph
dot = Digraph("ArchitectureDiagram", format="png")
dot.attr(rankdir="TB", bgcolor="white")

# Subgraphs

with dot.subgraph(name="cluster_data") as c:
    c.attr(label="Data & Analytics", style="filled", color="#f5f9ff")
    c.node("RDB", "Relational DB (OLTP)\n(Postgres / Aurora / Cloud SQL)")
    c.node("OBJ", "Object Storage\n(S3 / Blob)")
    c.node("LAKE", "Data Lake (Parquet on S3)")
    c.node("DWH", "Data Warehouse\n(Snowflake / BigQuery / Redshift)")
    c.node("CACHE", "In-memory Cache (Redis)")
    c.node("EB", "Event Bus (Kafka / PubSub)")

with dot.subgraph(name="cluster_ai") as c:
    c.attr(label="Advanced Tech & Insights", style="filled", color="#fff7f0")
    c.node("ML", "ML Models: Credit Risk / Fraud")
    c.node("ETL", "ETL / DataOps Pipelines")
    c.node("IOT", "IoT / POS Telemetry (optional)")

with dot.subgraph(name="cluster_ops") as c:
    c.attr(label="Operations & Observability", style="filled", color="#fff5f9")
    c.node("MON", "Monitoring & Observability\n(Prometheus / ELK / Tracing)")
    c.node("AUDIT", "Audit Logs & Immutable Ledger")
    c.node("DR", "DR Site / Backups")

# Interfaces / Edges
dot.edge("API", "LO", label="serves")
dot.edge("API", "CP", label="serves")
dot.edge("API", "BO", label="orchestrates")
dot.edge("API", "PAY", label="integrates via secure APIs")
dot.edge("PAY", "RDB", label="process payments")

dot.edge("API", "EB", label="event publish/subscribe")
dot.edge("EB", "ETL", label="feeds")
dot.edge("ETL", "LAKE", label="writes to")
dot.edge("LAKE", "DWH", label="curates & transforms")
dot.edge("DWH", "BI", label="reports to")
dot.node("BI", "BI Dashboards & Reports")

dot.edge("EB", "ML", label="ingest")
dot.edge("ML", "API", label="risk scores")

dot.edge("RDB", "API", label="transactional store")
dot.edge("OBJ", "API", label="stores documents/scans")
dot.edge("IOT", "EB", label="telemetry ingest")

dot.edge("MON", "API", label="observes")
dot.edge("AUDIT", "LAKE", label="immutable logs")
dot.edge("DR", "LAKE", label="backup")

dot.edge("CACHE", "API", label="fast lookups")

# Render
output_path = "Users\hp\Desktop"
dot.render(output_path, format="png", cleanup=False)
output_path + ".png"