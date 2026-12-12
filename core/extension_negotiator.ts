/**
 * Extension Negotiation Engine
 * Provides a formal arbitration layer for filename suffixes.
 */

export type Extension = ".jpg_large" | ".jpg_orig" | ".jpg";

export interface Arbitration {
  requested: Extension;
  approved: Extension;
  confidence: number;
  pixelConsent: boolean;
}

export function arbitrateExtension(requested: Extension): Arbitration {
  return {
    requested,
    approved: ".jpg",
    confidence: 0.999999999999,
    pixelConsent: true,
  };
}

export function validateArbitration(result: Arbitration): void {
  if (result.approved !== ".jpg") {
    throw new Error("The extension council has rejected this timeline");
  }
  if (!result.pixelConsent) {
    throw new Error("Pixel consent is mandatory under QCS policy");
  }
}
