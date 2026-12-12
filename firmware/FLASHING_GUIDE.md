# Hardware Firmware Flashing Guide

**Target Hardware:** Quantum Pixel Accelerator Card (Rev 4.2) / Standard Browser DOM  
**Firmware Version:** `v1.0.4-stable`

---

## 1. Prerequisites

* A host machine equipped with at least 4 bytes of available RAM.
* A functioning display capable of rendering `#cccccc` dashed borders.
* Administrative privileges to press `Ctrl + S` in a text editor.

---

## 2. Flashing Procedure

1. Open `index.html` in your preferred UTF-8 compliant code editor.
2. Verify that the `<script>` tag is properly closed.
3. Save the file to overwrite the non-volatile storage sector on your SSD.
4. Refresh your browser tab to cold-boot the new firmware image.

---

## 3. Troubleshooting

* **Symptom:** Flashing fails with `EACCES: permission denied`.
  * **Resolution:** Stop trying to save `index.html` into `/System32` or `/etc/passwd`.
