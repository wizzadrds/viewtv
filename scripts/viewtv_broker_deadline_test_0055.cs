// Reproducible deadline test using an in-memory timeout-capable stream.
using System;
using System.IO;
using System.Threading;
public sealed class ViewtvSlowStream0055 : MemoryStream {
    private int timeout;
    public override bool CanTimeout { get { return true; } }
    public override int ReadTimeout { get { return timeout; } set { timeout=value; } }
    public override int Read(byte[] buffer,int offset,int count) {
        Thread.Sleep(timeout+5);
        throw new IOException("Synthetic timeout");
    }
}
public static class ViewtvDeadlineTest0055 {
    public static bool Run() {
        using(var s=new ViewtvSlowStream0055()) {
            var clock=System.Diagnostics.Stopwatch.StartNew();
            bool accepted=ViewtvDeadline0055.VerifyOne(s,new byte[32],50);
            return !accepted && s.ReadTimeout>0 && s.ReadTimeout<=50 && clock.ElapsedMilliseconds<2000;
        }
    }
}
