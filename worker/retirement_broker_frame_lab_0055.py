"""Bounded binary framing for the offline Docker/Windows protocol."""
import struct

def encode(raw, signature):
    if type(raw) is not bytes or not 1 <= len(raw) <= 512 or type(signature) is not bytes or len(signature)!=32:
        raise ValueError("Invalid frame")
    return struct.pack(">H",len(raw))+raw+signature

def decode(frame):
    if type(frame) is not bytes or not 35 <= len(frame) <= 546:
        raise ValueError("Invalid frame")
    size=struct.unpack(">H",frame[:2])[0]
    if not 1 <= size <= 512 or len(frame)!=size+34:
        raise ValueError("Invalid frame length")
    return frame[2:2+size],frame[2+size:]
