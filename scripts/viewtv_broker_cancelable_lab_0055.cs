using System;
using System.IO;
using System.Threading;
public static class ViewtvCancelable0055 {
    // Owns the stream. Never dispatches commands.
    public static bool Verify(Stream stream, byte[] key, int milliseconds) {
        if(stream==null || milliseconds<1 || milliseconds>5000) return false;
        using(stream) {
            var task=System.Threading.Tasks.Task.Factory.StartNew<bool>(() => {
                try { return ViewtvReceiver0055.VerifyOne(stream,key); }
                catch(IOException) { return false; }
                catch(ObjectDisposedException) { return false; }
            });
            if(task.Wait(milliseconds)) return task.Result;
            stream.Dispose();
            return false;
        }
    }
}
