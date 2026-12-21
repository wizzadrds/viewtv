// Offline receiver with a total read deadline; no network listener.
using System;
using System.IO;
using System.Diagnostics;
public static class ViewtvDeadline0055 {
    public static bool VerifyOne(Stream s, byte[] key, int milliseconds) {
        if(s==null || !s.CanRead || !s.CanTimeout || milliseconds<1 || milliseconds>5000) return false;
        var clock=Stopwatch.StartNew();
        try {
            byte[] header=new byte[2];
            if(!Read(s,header,0,2,clock,milliseconds)) return false;
            int n=(header[0]<<8)|header[1];
            if(n<1 || n>512) return false;
            byte[] frame=new byte[n+34];
            frame[0]=header[0]; frame[1]=header[1];
            return Read(s,frame,2,n+32,clock,milliseconds) && ViewtvFrame0055.Verify(frame,key);
        } catch(IOException) { return false; }
    }
    private static bool Read(Stream s,byte[] b,int offset,int count,Stopwatch clock,int limit) {
        while(count>0) {
            long remaining=limit-clock.ElapsedMilliseconds;
            if(remaining<=0) return false;
            s.ReadTimeout=(int)remaining;
            int n=s.Read(b,offset,count);
            if(n<=0 || clock.ElapsedMilliseconds>=limit) return false;
            offset+=n; count-=n;
        }
        return true;
    }
}
