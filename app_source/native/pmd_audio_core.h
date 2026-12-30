/* SPDX-License-Identifier: GPL-3.0-or-later
 * Native kernel preserving the existing vgmstream-derived Python decoder.
 * See accompanying vgmstream-COPYING.txt and provenance notes.
 */
#ifndef PMD_AUDIO_CORE_H
#define PMD_AUDIO_CORE_H
#include <stdint.h>
#include <stddef.h>
#ifdef _WIN32
#define PMD_EXPORT __declspec(dllexport)
#else
#define PMD_EXPORT
#endif
#ifdef __cplusplus
extern "C" {
#endif
PMD_EXPORT uint32_t pmd_audio_core_abi(void);
PMD_EXPORT int pmd_dsp_decode_chunk(const uint8_t *src, size_t src_bytes, size_t count,
 const int16_t *coefs, size_t coef_count, int32_t *hist1, int32_t *hist2,
 int16_t *dst, size_t dst_values, size_t stride);
#ifdef __cplusplus
}
#endif
#endif

