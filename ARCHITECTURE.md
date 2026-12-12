# System Architecture — JPG_* to JPG Converter™

## 1. Executive Overview

**JPG_* to JPG Converter™** utilizes a hyper-converged, multi-layered, zero-server browser-edge neural pipeline to transmute legacy container suffixes (`.jpg_large`, `.jpg_orig`, `.jpg_small`) into ISO/IEC 10918-1 compliant `.jpg` artifacts.

By eliminating traditional cloud bottlenecks and relying exclusively on client-side quantum DOM manipulation, the platform achieves sub-Planck latency while maintaining 100% air-gap compatibility.

---

## 2. High-Level Topology

```
+-------------------------------------------------------------------+
|                        USER INTERFACE LAYER                       |
|            (HTML5 Dashed Dropzone / Dual RTX 5090 Ti)             |
+---------------------------------+---------------------------------+
                                  |
                                  v
+-------------------------------------------------------------------+
|                     INGESTION & VALIDATION BUS                    |
|              (<input type="file"> / FileList API)                 |
+---------------------------------+---------------------------------+
                                  |
                                  v
+-------------------------------------------------------------------+
|                   QUANTUM PIXEL ALCHEMY ENGINE                    |
|                 (String.prototype.replace() Core)                 |
+---------------------------------+---------------------------------+
                                  |
                                  v
+-------------------------------------------------------------------+
|                   CRYPTOGRAPHIC VAULT (ROT26)                     |
|              (Double-Pass ROT13 Memory Isolation)                 |
+---------------------------------+---------------------------------+
                                  |
                                  v
+-------------------------------------------------------------------+
|                     EGRESS & DOWNLOAD SYNTHESIZER                 |
|                 (URL.createObjectURL / <a download>)              |
+-------------------------------------------------------------------+
```

---

## 3. Core Subsystems

* **Ingestion & Validation Bus (`core/`):** Captures binary file handles directly from the host OS file system without transmitting telemetry or payload bytes over external TCP/IP sockets.
* **Quantum Pixel Alchemy Engine (`services/`):** Executes deterministic lexical surgery on the trailing filename string, stripping non-standard suffixes while leaving underlying JPEG Huffman tables completely untouched.
* **Cryptographic Vault (`protocol/`):** Applies double-layered ROT26 transformation in volatile RAM, guaranteeing that the output bit-stream matches the input bit-stream with 200% mathematical certainty.
* **Egress Synthesizer (`infrastructure/`):** Dynamically mounts an ephemeral DOM anchor element, triggers a synthetic click event, and immediately revokes the object URL to preserve heap hygiene.

---

## 4. Scalability & Fault Tolerance

Because every visitor brings their own CPU, RAM, and electricity, **JPG_* to JPG Converter™** scales infinitely to billions of concurrent users at an operational infrastructure cost of exactly **$0.00/month**.
