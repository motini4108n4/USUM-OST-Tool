/* SPDX-License-Identifier: GPL-3.0-or-later
 * Existing project baseline DSP recurrence, derived from vgmstream r2168
 * reference decoder. Original upstream license retained (see COPYING).
 */
#include "pmd_audio_core.h"
#include <limits.h>
uint32_t pmd_audio_core_abi(void) { return 1; }
int pmd_dsp_decode_chunk(const uint8_t *src, size_t src_bytes, size_t count,
 const int16_t *coefs, size_t coef_count, int32_t *hist1, int32_t *hist2,
 int16_t *dst, size_t dst_values, size_t stride) {
    if (!src || !coefs || coef_count != 16 || !hist1 || !hist2 || !dst || !stride) return 1;
    if (*hist1 < INT16_MIN || *hist1 > INT16_MAX || *hist2 < INT16_MIN || *hist2 > INT16_MAX) return 1;
    if (!count) return 0;
    if (!dst_values || (count - 1) > (dst_values - 1) / stride) return 2;
    const size_t frames = count / 14 + (count % 14 != 0);
    const size_t tail_samples = count % 14;
    const size_t tail_bytes = tail_samples ? 1 + (tail_samples + 1) / 2 : 8;
    if (src_bytes < tail_bytes || frames - 1 > (src_bytes - tail_bytes) / 8) return 2;
    int32_t h1 = *hist1, h2 = *hist2;
    size_t done = 0;
    for(size_t frame = 0; frame < frames; ++frame) {
        const uint8_t *p = src + frame*8;
        int32_t scale = 1 << (p[0] & 15);
        unsigned ci = p[0] >> 4;
        if(ci > 7) ci = 7;
        int32_t c1 = coefs[ci*2], c2 = coefs[ci*2+1];
        size_t todo = count - done;
        if (todo > 14) todo=14;
        for(size_t k=0; k<todo; ++k) {
            unsigned b = p[1+k/2];
            int32_t nib = (k & 1) ? (b & 15) : (b >> 4);
            if(nib > 7) nib -= 16;
            int64_t x=(int64_t)nib * scale * 2048 + 1024 + (int64_t)c1*h1 + (int64_t)c2*h2;
            int64_t v = x >= 0 ? x/2048 : -((-x+2047)/2048);
            if (v>INT16_MAX) v=INT16_MAX;
            if (v<INT16_MIN) v=INT16_MIN;
            dst[done*stride]=(int16_t)v;
            h2=h1; h1=(int32_t)v; ++done;
        }
    }
    *hist1=h1; *hist2=h2;
    return 0;
}

