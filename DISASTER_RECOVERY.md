# Business Continuity & Disaster Recovery Plan (BCP/DRP)

**Document ID:** DRP-2026-Q4  
**Recovery Time Objective (RTO):** 1.5 Seconds  
**Recovery Point Objective (RPO):** 0 Bytes

---

## 1. Purpose

This document outlines mission-critical recovery procedures in the event of a catastrophic failure affecting **JPG_* to JPG Converter™**.

---

## 2. Incident Classification & Response Protocols

### Scenario A: Browser Tab Unresponsive / Frozen
* **Severity:** Level 1 (Critical)
* **Root Cause:** User dragged a 90 GB uncompressed `.iso` file into the dropzone.
* **Recovery Procedure:**
  1. Press `Ctrl + W` (Windows/Linux) or `Cmd + W` (macOS).
  2. Open a new browser tab.
  3. Navigate back to `index.html`.
  4. Breathe deeply.

### Scenario B: Accidental Page Refresh
* **Severity:** Level 2 (Moderate)
* **Root Cause:** Cat walked across the `F5` key.
* **Recovery Procedure:**
  1. Wait 40 milliseconds for the page to reload from local browser cache.
  2. Resume operations immediately.

### Scenario C: Global Submarine Fiber-Optic Cable Severance
* **Severity:** Level 0 (Irrelevant)
* **Root Cause:** Shark bite in the Atlantic Ocean.
* **Recovery Procedure:**
  1. Do nothing. Because **JPG_* to JPG Converter™** operates 100% locally without external dependencies, global internet outages have zero operational impact.

---

## 3. Annual DR Drills

Disaster recovery drills are conducted every Tuesday by unplugging the office Wi-Fi router and confirming that the dashed dropzone border remains visible.
