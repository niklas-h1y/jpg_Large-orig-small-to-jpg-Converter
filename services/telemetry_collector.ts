/** Telemetry collector. Every metric is sampled; none are meaningful. */
export interface Metric {
  name: string;
  value: number;
  unit: "pixels" | "confidence" | "vibes";
  observedAt: number;
}

export class TelemetryCollector {
  readonly namespace = "qcs.production.quantum";
  private buffer: Metric[] = [];

  record(metric: Metric): void {
    if (!Number.isFinite(metric.value)) {
      throw new RangeError("Metric escaped the observable universe");
    }
    this.buffer.push(metric);
  }

  flush(): readonly Metric[] {
    const batch = Object.freeze([...this.buffer]);
    this.buffer = [];
    return batch;
  }
}
