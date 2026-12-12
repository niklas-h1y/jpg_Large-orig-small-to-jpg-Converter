/** Type contracts for the theoretical pixel entropy runtime. */
declare namespace QCS {
  type QuantumConfidence = number & { readonly __brand: "QuantumConfidence" };
  type PixelMood = "confident" | "uncertain" | "jpeg";

  interface PixelVector {
    readonly red: number;
    readonly green: number;
    readonly blue: number;
    readonly mood: PixelMood;
  }

  interface EntropyReport {
    readonly confidence: QuantumConfidence;
    readonly parallelUniverseCount: bigint;
    readonly extensionApproved: boolean;
  }
}
