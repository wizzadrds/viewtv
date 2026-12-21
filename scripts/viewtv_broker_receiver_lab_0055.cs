// Offline bounded stream receiver; authenticates only, never executes.
using System;
using System.IO;
public static class ViewtvReceiver0055 {
    private static bool ReadExact(Stream s, byte[] b, int offset, int count) {
        while(count>0) {
            int n=s.Read(b,offset,count);
            if(n<=0) return false;
            offset+=n; count-=n;
        }
        return true;
    }
    public static bool VerifyOne(Stream s, byte[] key) {
        if(s==null || !s.CanRead) return false;
        byte[] header=new byte[2];
        if(!ReadExact(s,header,0,2)) return false;
        int n=(header[0]<<8)|header[1];
        if(n<1 || n>512) return false;
        byte[] frame=new byte[n+34];
        frame[0]=header[0]; frame[1]=header[1];
        if(!ReadExact(s,frame,2,n+32)) return false;
        return ViewtvFrame0055.Verify(frame,key);
    }
}
