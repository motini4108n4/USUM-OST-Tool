# SPDX-License-Identifier: GPL-3.0-or-later
import ctypes as C
from array import array
from pathlib import Path
import bcstm
_python_decode = bcstm.decode_to_samples
# The bundled DLL is resolved only beside this module (PyInstaller _MEIPASS),
# or in the explicit source-native directory, never PATH or CWD.
NATIVE_AVAILABLE=False
NATIVE_LOAD_ERROR=""
kernel=None
try:
    module_dir=Path(__file__).resolve().parent
    core_path=module_dir/"pmd_audio_core.dll"
    if not core_path.is_file():
        core_path=module_dir.parent/"native"/"pmd_audio_core.dll"
    dll=C.CDLL(str(core_path))
    dll.pmd_audio_core_abi.restype=C.c_uint32
    if dll.pmd_audio_core_abi()!=1:
        raise RuntimeError("unsupported audio core ABI")
    kernel=dll.pmd_dsp_decode_chunk
    kernel.argtypes=[C.c_void_p,C.c_size_t,C.c_size_t,C.POINTER(C.c_int16),C.c_size_t,C.POINTER(C.c_int32),C.POINTER(C.c_int32),C.c_void_p,C.c_size_t,C.c_size_t]
    kernel.restype=C.c_int
    NATIVE_AVAILABLE=True
except (OSError,AttributeError,RuntimeError) as exc:
    NATIVE_LOAD_ERROR=type(exc).__name__

def backend_description():
    if NATIVE_AVAILABLE:
        return "DSP-ADPCM backend: native audio core ABI 1"
    return "DSP-ADPCM backend: Python fallback (native core unavailable: %s)" % NATIVE_LOAD_ERROR

def decode_to_samples(info,should_stop=None):
    if not NATIVE_AVAILABLE or info["codec"]!=2: return _python_decode(info,should_stop)
    channels=info["channels"]; data=info["data"]; start=info["start_offset"]
    avail=len(data)-start
    last=info.get("interleave_last_block_size") or 0
    fb,spf,block,full,tail=bcstm.layout_bounds(2,info["interleave"],channels,avail,last)
    cap=bcstm.channel_frames(2,info["interleave"],channels,avail,last)
    n=min(info["num_samples"],cap)
    if n<=0: raise bcstm.BCSTMError("no audio data")
    out=array('h',[0])*(n*channels)
    rawptr=C.cast(C.c_char_p(data),C.c_void_p).value
    outptr=C.addressof((C.c_int16*len(out)).from_buffer(out))
    for ch in range(channels):
        h1=C.c_int32(0);h2=C.c_int32(0); coeffs=(C.c_int16*16)(*info["coefs"][ch]); done=0
        while done<n:
            if should_stop is not None and should_stop.is_set(): raise InterruptedError("stopped by user")
            frm=done//14
            if channels==1:
                offset=start+frm*8
                frames=min(4096,(len(data)-offset)//8)
            else:
                fpb=block//8; blk,rem=divmod(frm,fpb)
                if blk<full:
                    offset=start+blk*block*channels+ch*block+rem*8
                    frames=min(4096,fpb-rem)
                else:
                    offset=start+full*block*channels+ch*tail+rem*8
                    frames=min(4096,tail//8-rem)
            if frames<=0 or offset<0 or offset+frames*8>len(data): raise bcstm.BCSTMError("invalid DSP geometry")
            count=min(n-done,frames*14)
            rc=kernel(rawptr+offset,frames*8,count,coeffs,16,C.byref(h1),C.byref(h2),outptr+2*(done*channels+ch),len(out)-done*channels-ch,channels)
            if rc: raise bcstm.BCSTMError("native DSP status %d"%rc)
            done+=count
    return out


