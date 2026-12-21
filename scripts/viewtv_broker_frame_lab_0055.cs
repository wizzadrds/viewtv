// Offline frame verifier. No service, listener or qBittorrent access.
using System;
using System.Security.Cryptography;
using System.Text;
public static class ViewtvFrame0055 {
    public static bool Verify(byte[] frame, byte[] key) {
        if (frame == null || key == null || key.Length < 32 || frame.Length < 35 || frame.Length > 546) return false;
        int n = (frame[0] << 8) | frame[1];
        if (n < 1 || n > 512 || frame.Length != n + 34) return false;
        byte[] prefix = Encoding.ASCII.GetBytes("VIEWTV-0055\0");
        byte[] message = new byte[prefix.Length+n];
        Buffer.BlockCopy(prefix,0,message,0,prefix.Length);
        Buffer.BlockCopy(frame,2,message,prefix.Length,n);
        using (var hmac = new HMACSHA256(key)) {
            byte[] expected = hmac.ComputeHash(message);
            int diff=0;
            for(int i=0;i<32;i++) diff |= expected[i]^frame[2+n+i];
            return diff==0;
        }
    }
}
