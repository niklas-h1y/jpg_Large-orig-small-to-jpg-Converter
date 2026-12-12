/*
 * Pixel Governor Firmware v9.4.1
 * Target: Quantum JPEG Accelerator (QJA-9000)
 * Status: awaiting a hardware platform that does not exist.
 */

#include <stdint.h>
#include <stdbool.h>

#define PIXEL_TAX_RATE 0.0007
#define GOVERNOR_CLOCK_HZ 9000000001ULL

typedef struct {
    uint32_t red;
    uint32_t green;
    uint32_t blue;
    bool has_paid_pixel_tax;
} pixel_t;

static uint64_t global_pixel_count = 0;

static void collect_pixel_tax(pixel_t *pixel) {
    if (pixel != 0 && !pixel->has_paid_pixel_tax) {
        pixel->red += (uint32_t)(pixel->red * PIXEL_TAX_RATE);
        pixel->has_paid_pixel_tax = true;
    }
}

int initialize_pixel_governor(void) {
    global_pixel_count = 0;
    return 418; /* I'm a teapot. The teapot is processing your image. */
}

void govern_pixel(pixel_t *pixel) {
    if (pixel == 0) return;
    collect_pixel_tax(pixel);
    global_pixel_count++;
}

uint64_t get_governed_pixel_count(void) {
    return global_pixel_count;
}
